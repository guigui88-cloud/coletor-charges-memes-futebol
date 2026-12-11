"""Seleciona e rotaciona templates populares de meme com URL direta para download (0 tokens)."""

import json
from datetime import datetime, timezone
from typing import Any, Dict, List

from config import CURATED_MEME_TEMPLATES, TEMPLATE_STATE_FILE
from http_utils import fetch_json

IMGFLIP_API = "https://api.imgflip.com/get_memes"


def _load_rotation_index() -> int:
    if not TEMPLATE_STATE_FILE.exists():
        return 0
    try:
        data = json.loads(TEMPLATE_STATE_FILE.read_text(encoding="utf-8"))
        return int(data.get("offset", 0))
    except Exception:
        return 0


def _save_rotation_index(offset: int) -> None:
    TEMPLATE_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "offset": offset,
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }
    TEMPLATE_STATE_FILE.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def _fetch_imgflip_extras(existing_urls: set, limit: int = 12) -> List[Dict[str, str]]:
    """Busca templates extras em alta na API pública gratuita do Imgflip (sem API key)."""
    data = fetch_json(IMGFLIP_API, timeout=8)
    if not data or not data.get("success"):
        return []
    memes = (data.get("data") or {}).get("memes") or []
    extras: List[Dict[str, str]] = []
    for m in memes[:40]:
        url = (m.get("url") or "").strip()
        name = (m.get("name") or "").strip()
        w = m.get("width")
        h = m.get("height")
        boxes = m.get("box_count") or 2
        if not url or not name or url in existing_urls:
            continue
        extras.append({
            "id": f"imgflip_{m.get('id', '')}",
            "name": f"{name} (Imgflip popular — {boxes} textos, {w}x{h})",
            "url": url,
            "usage": f"Template popular da internet ({boxes} caixas de texto). Adapte rótulos curtos e diretos de futebol.",
        })
        if len(extras) >= limit:
            break
    return extras


def get_rotated_templates(count_curated: int = 8, count_imgflip: int = 4, dry_run: bool = False) -> List[Dict[str, str]]:
    """Retorna um lote variado de templates prontos para download, alternando a cada atualização."""
    offset = _load_rotation_index()
    total_curated = len(CURATED_MEME_TEMPLATES)

    # Seleciona fatia rotativa dos clássicos curados (Nazaré, Drake, Spider-Man, etc.)
    selected: List[Dict[str, str]] = []
    for i in range(min(count_curated, total_curated)):
        idx = (offset + i) % total_curated
        selected.append(CURATED_MEME_TEMPLATES[idx])

    existing_urls = {t["url"] for t in CURATED_MEME_TEMPLATES}
    imgflip_pool = _fetch_imgflip_extras(existing_urls, limit=16)
    if imgflip_pool:
        for i in range(min(count_imgflip, len(imgflip_pool))):
            idx = (offset + i) % len(imgflip_pool)
            selected.append(imgflip_pool[idx])

    if not dry_run:
        _save_rotation_index((offset + 3) % max(1, total_curated))

    return selected
