#!/usr/bin/env python3
"""Gera o Dossiê de Pautas para Charges e Memes de Futebol (output/pautas_humor_hoje.md) com 0 tokens de IA.

Uso:
    python3 generate_humor_dossier.py             # Gera o dossiê e atualiza caches/rotação
    python3 generate_humor_dossier.py --dry-run   # Gera sem girar a rotação de templates
"""

import argparse
import json
import os
import time
import urllib.request
from datetime import datetime
from typing import Any, Dict, List

from buzz_collector import collect_humor_buzz
from config import DOSSIER_FILE
from http_utils import BRT
from meme_templates import get_rotated_templates
from people_refs import resolve_people_references


def _render_story_item(it: Dict[str, Any]) -> str:
    src = it.get("source") or "Fonte"
    age = f" | {it['age']}" if it.get("age") else ""
    title = it.get("title") or ""
    summary = it.get("summary") or ""
    url = it.get("url") or ""
    people = it.get("people") or []
    people_tag = f" | Personagens: {', '.join(people)}" if people else ""
    if summary:
        return f"- **[{src}{age}]** {title} — {summary}{people_tag} | Link: {url}"
    return f"- **[{src}{age}]** {title}{people_tag} | Link: {url}"


def _format_match_dt(dt: Any, with_time: bool = False) -> str:
    if not dt:
        return ""
    local = dt.astimezone(BRT)
    return local.strftime("%d/%m %H:%M") if with_time else local.strftime("%d/%m")


def _build_markdown(
    buzz: Dict[str, Any],
    people_refs: List[Dict[str, str]],
    templates: List[Dict[str, str]],
) -> str:
    now_brt = datetime.now(BRT)
    date_label = now_brt.strftime("%d/%m/%Y às %H:%M (BRT)")

    lines: List[str] = [
        f"# FONTE DE PAUTAS — CHARGES & MEMES FUTEBOLAGEM ({date_label})",
        "",
        "> **Instrução para o Grok Bot:** Todos os assuntos em alta, reações da torcida, placares, fotos de referência e templates abaixo já foram coletados, filtrados para monetização segura e atualizados automaticamente fora da IA. **NÃO faça buscas na web nem no X para procurar pautas** — escolha direto um tema abaixo (que ainda não foi usado hoje em `/workspace/charges/` ou `/workspace/memes/`) e foque 100% em criar a melhor piada/charge/meme.",
        "",
        "---",
        "",
        "## SEÇÃO 1 — TOP PAUTAS PARA CHARGE SATÍRICA (IRONIAS, CRISES, DIRIGENTES, ASPAS E PERSONAGENS REAIS)",
        "",
    ]

    top_charges = buzz.get("top_charges") or []
    if top_charges:
        for it in top_charges:
            lines.append(_render_story_item(it))
    else:
        lines.append("- _(Nenhum item coletado nesta atualização.)_")

    lines.extend([
        "",
        "---",
        "",
        "## SEÇÃO 2 — TOP PAUTAS PARA MEME (ZOEIRA, REAÇÕES DA TORCIDA, RIVALIDADES & ASSUNTOS EM ALTA)",
        "",
    ])

    trends = buzz.get("google_trends") or []
    if trends:
        lines.append("### Picos em tempo real no Brasil (Google Trends — Futebol)")
        for tr in trends:
            traffic = f" ({tr['traffic']} buscas)" if tr.get("traffic") else ""
            age = f" | {tr['age']}" if tr.get("age") else ""
            hl = f" — {tr['headline']}" if tr.get("headline") else ""
            link = f" | Link: {tr['url']}" if tr.get("url") else ""
            lines.append(f"- **[Trend BR{age}]** **{tr['term']}**{traffic}{hl}{link}")
        lines.append("")

    lines.append("### Assuntos quentes, frases e zoeira nos portais e redes")
    top_memes = buzz.get("top_memes") or []
    if top_memes:
        for it in top_memes:
            lines.append(_render_story_item(it))
    else:
        lines.append("- _(Nenhum item coletado nesta atualização.)_")

    lines.extend([
        "",
        "---",
        "",
        "## SEÇÃO 3 — PLACARES QUENTES, GOLEADAS & JOGOS GRANDES",
        "",
        "### Resultados recentes / ao vivo",
    ])

    recent = buzz.get("recent_matches") or []
    if recent:
        for m in recent:
            d = _format_match_dt(m.get("dt"), with_time=False)
            tags = f" [{' | '.join(m['tags'])}]" if m.get("tags") else ""
            score = (
                f"**{m['home_score']}x{m['away_score']}**"
                if m.get("home_score") is not None and m.get("away_score") is not None
                else "x"
            )
            link = f" | Ficha: {m['url']}" if m.get("url") else ""
            lines.append(f"- **[{m['league']} | {d}]**{tags} {m['home']} {score} {m['away']}{link}")
    else:
        lines.append("- _(Sem resultados recentes nas ligas monitoradas.)_")

    upcoming = buzz.get("upcoming_matches") or []
    if upcoming:
        lines.extend(["", "### Próximos jogos grandes (bons para meme de pré-jogo / expectativa)"])
        for m in upcoming:
            d = _format_match_dt(m.get("dt"), with_time=True)
            link = f" | Link: {m['url']}" if m.get("url") else ""
            lines.append(f"- **[{m['league']} | {d}]** {m['home']} x {m['away']}{link}")

    lines.extend([
        "",
        "---",
        "",
        "## SEÇÃO 4 — FOTOS DE REFERÊNCIA PRONTAS (PERSONAGENS REAIS EM ALTA HOJE)",
        "",
        "_(Links diretos da Wikipedia/Wikimedia para baixar em `/workspace/charges/AAAA-MM-DD/ref/` ou `/workspace/memes/AAAA-MM-DD/ref/` sem precisar pesquisar. Se precisar de alguém fora desta lista, aí sim busque a foto real.)_",
        "",
    ])

    if people_refs:
        for p in people_refs:
            lines.append(f"- **{p['name']}** — Foto direta: {p['image_url']}")
    else:
        lines.append("- _(Nenhum personagem com foto pré-carregada nesta rodada.)_")

    lines.extend([
        "",
        "---",
        "",
        "## SEÇÃO 5 — TEMPLATES DE MEME POPULARES PRONTOS PARA DOWNLOAD (LOTE ROTATIVO)",
        "",
        "_(Links diretos de imagens limpas do Imgflip. Alterne os formatos ao longo dos dias e combine com texto em PIL 1080x1350 ou recortes de personagens reais.)_",
        "",
    ])

    for t in templates:
        lines.append(f"- **{t['name']}** — {t['usage']} | Imagem direta: {t['url']}")

    lines.append("")
    return "\n".join(lines)


def _upload_to_gist_if_configured(content: str) -> bool:
    gist_id = os.environ.get("GIST_ID", "").strip()
    gist_token = os.environ.get("GIST_TOKEN", "").strip()
    if not gist_id or not gist_token:
        return False

    url = f"https://api.github.com/gists/{gist_id}"
    payload = json.dumps({
        "description": f"Fonte de Pautas Charges & Memes Futebolagem — atualizado em {datetime.now(BRT).strftime('%d/%m/%Y %H:%M BRT')}",
        "files": {
            "pautas_humor_hoje.md": {"content": content},
        },
    }).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=payload,
        method="PATCH",
        headers={
            "Authorization": f"Bearer {gist_token}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "coletor-charges-memes-futebol",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return 200 <= resp.status < 300
    except Exception as exc:
        print(f"[AVISO] Falha ao atualizar Gist: {exc}")
        return False


def main() -> int:
    parser = argparse.ArgumentParser(description="Gera o dossiê de charges e memes de futebol (0 tokens de IA).")
    parser.add_argument("--dry-run", action="store_true", help="Não avança o índice de rotação de templates")
    parser.add_argument("--debug", action="store_true", help="Mostra logs detalhados de HTTP")
    args = parser.parse_args()
    if args.debug:
        os.environ["DEBUG_HTTP"] = "1"

    t0 = time.time()

    print("[1/4] Coletando notícias, zoeira da torcida, Google Trends e placares ESPN...")
    buzz = collect_humor_buzz()
    print(
        f"      Brutos: {buzz['total_raw_items']} | "
        f"Top Charges: {len(buzz['top_charges'])} | "
        f"Top Memes: {len(buzz['top_memes'])} | "
        f"Trends BR: {len(buzz['google_trends'])} | "
        f"Jogos: {len(buzz['recent_matches'])} recentes / {len(buzz['upcoming_matches'])} próximos"
    )

    print("[2/4] Extraindo personagens reais e buscando fotos de referência (Wikipedia)...")
    combined_items = buzz["top_charges"] + buzz["top_memes"]
    people_refs = resolve_people_references(combined_items, max_people=14)
    print(f"      Personagens com foto pronta: {len(people_refs)}")

    print("[3/4] Selecionando lote rotativo de templates de meme (Imgflip + Clássicos)...")
    templates = get_rotated_templates(count_curated=8, count_imgflip=4, dry_run=args.dry_run)
    print(f"      Templates selecionados: {len(templates)}")

    print("[4/4] Montando output/pautas_humor_hoje.md...")
    md = _build_markdown(buzz, people_refs, templates)
    DOSSIER_FILE.parent.mkdir(parents=True, exist_ok=True)
    DOSSIER_FILE.write_text(md, encoding="utf-8")

    gist_ok = _upload_to_gist_if_configured(md)
    elapsed = time.time() - t0
    est_tokens = max(1, len(md) // 4)

    print(f"\nConcluído em {elapsed:.1f}s!")
    print(f"Arquivo gerado: {DOSSIER_FILE}")
    print(f"Tamanho: {len(md):,} caracteres (~{est_tokens:,} tokens estimados para o Grok Bot)")
    if os.environ.get("GIST_ID"):
        print(f"Upload para GitHub Gist: {'OK' if gist_ok else 'FALHOU'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
