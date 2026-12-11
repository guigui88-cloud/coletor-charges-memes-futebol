"""Extrai personagens reais das pautas e busca fotos de referência na Wikipedia (0 tokens)."""

import json
import re
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional, Tuple

from config import KNOWN_PEOPLE, PEOPLE_CACHE_FILE
from http_utils import fetch_json, normalize_text

WIKI_HEADERS = {
    "User-Agent": "ColetorChargesMemesFutebol/1.0 (https://github.com/guigui88-cloud; editorial-ref)",
    "Accept": "application/json",
}

CACHE_TTL_DAYS = 30

# Nomes curtos que exigem contexto de clube/seleção para evitar falsos positivos
CONTEXT_GUARDED_KEYS = {
    "pedro": ("flamengo", "seleção", "selecao", "atacante", "artilheiro", "gol"),
    "jefferson": ("botafogo", "goleiro", "ídolo", "idolo"),
    "oscar": ("são paulo", "sao paulo", "meia", "tricolor"),
    "cuca": ("atlético", "atletico", "galo", "técnico", "treinador"),
    "bap": ("flamengo", "presidente", "diretoria"),
    "tite": ("técnico", "treinador", "flamengo", "corinthians", "seleção", "selecao", "cruzeiro"),
    "rias": ("palmeiras", "fluminense", "toluca", "colombiano", "mundial"),
    "arias": ("palmeiras", "fluminense", "toluca", "colombiano", "mundial"),
}


def _load_cache() -> Dict[str, Any]:
    if not PEOPLE_CACHE_FILE.exists():
        return {}
    try:
        data = json.loads(PEOPLE_CACHE_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _save_cache(cache: Dict[str, Any]) -> None:
    PEOPLE_CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    PEOPLE_CACHE_FILE.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")


def _fetch_wiki_photo(wiki_spec: str) -> Optional[Dict[str, str]]:
    """Busca thumbnail/imagem principal da Wikipedia via REST API pública."""
    if ":" in wiki_spec:
        lang, title = wiki_spec.split(":", 1)
    else:
        lang, title = "pt", wiki_spec

    langs_to_try = [lang] + (["en"] if lang == "pt" else [])

    for lg in langs_to_try:
        encoded = urllib.parse.quote(title.replace(" ", "_"), safe="")
        url = f"https://{lg}.wikipedia.org/api/rest_v1/page/summary/{encoded}"
        data = fetch_json(url, timeout=8, extra_headers=WIKI_HEADERS)
        if not data or data.get("type") == "https://mediawiki.org/wiki/HyperSwitch/errors/not_found":
            continue

        thumb = (data.get("thumbnail") or {}).get("source") or ""
        orig = (data.get("originalimage") or {}).get("source") or ""
        page_url = ((data.get("content_urls") or {}).get("desktop") or {}).get("page") or ""

        # Usa a URL exata devolvida pela API da Wikipedia (evita alterar tamanho de thumb)
        img_url = ""
        for candidate in (thumb, orig):
            low = candidate.lower()
            if candidate and not low.endswith(".svg") and "flag_of_" not in low and "logo" not in low:
                img_url = candidate
                break

        if img_url:
            return {
                "image_url": img_url,
                "wiki_url": page_url,
                "fetched_at": datetime.now(timezone.utc).isoformat(),
            }

    return None


def extract_people_from_text(text: str) -> List[Tuple[str, str]]:
    """Retorna lista única de (Nome de Exibição, wiki_spec) encontrados no texto."""
    norm = normalize_text(text)
    if not norm:
        return []

    found: Dict[str, str] = {}
    # Ordena chaves mais longas primeiro (ex.: "dorival júnior" antes de "dorival")
    for key in sorted(KNOWN_PEOPLE.keys(), key=len, reverse=True):
        norm_key = normalize_text(key)
        if not re.search(rf"\b{re.escape(norm_key)}\b", norm):
            continue
        if key in CONTEXT_GUARDED_KEYS:
            guards = CONTEXT_GUARDED_KEYS[key]
            if not any(normalize_text(g) in norm for g in guards):
                continue
        display_name, wiki_spec = KNOWN_PEOPLE[key]
        if display_name not in found:
            found[display_name] = wiki_spec

    return list(found.items())


def resolve_people_references(items: List[Dict[str, Any]], max_people: int = 14) -> List[Dict[str, str]]:
    """Identifica os personagens reais mais citados nas pautas e retorna URLs diretas de foto."""
    counts: Dict[str, int] = {}
    specs: Dict[str, str] = {}

    for it in items:
        combined = f"{it.get('title', '')} {it.get('summary', '')}"
        people = extract_people_from_text(combined)
        it["people"] = [p[0] for p in people]
        for display_name, wiki_spec in people:
            counts[display_name] = counts.get(display_name, 0) + 1
            specs[display_name] = wiki_spec

    ranked = sorted(counts.keys(), key=lambda name: counts[name], reverse=True)[:max_people]
    if not ranked:
        return []

    cache = _load_cache()
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(days=CACHE_TTL_DAYS)
    dirty = False

    to_fetch: List[Tuple[str, str]] = []
    cached_results: Dict[str, Dict[str, str]] = {}

    for name in ranked:
        entry = cache.get(name)
        valid = False
        if isinstance(entry, dict) and entry.get("image_url") and entry.get("fetched_at"):
            try:
                dt = datetime.fromisoformat(entry["fetched_at"].replace("Z", "+00:00"))
                if dt >= cutoff:
                    valid = True
            except Exception:
                pass
        if valid:
            cached_results[name] = entry
        else:
            to_fetch.append((name, specs[name]))

    if to_fetch:
        with ThreadPoolExecutor(max_workers=6) as pool:
            futs = {pool.submit(_fetch_wiki_photo, spec): name for name, spec in to_fetch}
            for fut in as_completed(futs):
                name = futs[fut]
                try:
                    res = fut.result()
                except Exception:
                    res = None
                if res:
                    cache[name] = res
                    cached_results[name] = res
                    dirty = True

    if dirty:
        _save_cache(cache)

    output: List[Dict[str, str]] = []
    for name in ranked:
        info = cached_results.get(name)
        if info and info.get("image_url"):
            output.append({
                "name": name,
                "mentions": str(counts[name]),
                "image_url": info["image_url"],
                "wiki_url": info.get("wiki_url", ""),
            })
    return output
