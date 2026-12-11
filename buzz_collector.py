"""Coletor em paralelo de assuntos quentes de futebol para Charges e Memes (0 tokens)."""

import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional, Tuple

from config import (
    BIG_CLUBS,
    CHARGE_HUMOR_SIGNALS,
    DAYS_AHEAD,
    DAYS_BACK,
    DIRECT_RSS_FEEDS,
    ESPN_LEAGUES,
    FOOTBALL_KEYWORDS,
    FOOTBALL_PORTAL_DOMAINS,
    GOOGLE_TRENDS_BR_RSS,
    HUMOR_QUERIES,
    MEME_VIRAL_SIGNALS,
    MONETIZATION_UNSAFE_TERMS,
    NON_FOOTBALL_BLOCKLIST,
    STRICT_FOOTBALL_TREND_TERMS,
)
from http_utils import (
    BRT,
    are_similar_titles,
    fetch_json,
    fetch_text,
    format_age_pt,
    google_news_rss_url,
    normalize_text,
    parse_date,
    parse_rss_or_atom,
    truncate,
)
from people_refs import extract_people_from_text

ESPN_SCOREBOARD_URL = "https://site.api.espn.com/apis/site/v2/sports/soccer/{slug}/scoreboard?dates={day}"


def _is_monetization_safe(text: str) -> bool:
    norm = f" {normalize_text(text)} "
    for bad in MONETIZATION_UNSAFE_TERMS:
        nb = normalize_text(bad)
        if nb and nb in norm:
            return False
    return True


def _is_non_football(text: str) -> bool:
    norm = normalize_text(text)
    return any(re.search(rf"\b{re.escape(normalize_text(bad))}\b", norm) for bad in NON_FOOTBALL_BLOCKLIST)


def _is_football_related(text: str) -> bool:
    if _is_non_football(text):
        return False
    norm = normalize_text(text)
    return any(re.search(rf"\b{re.escape(normalize_text(kw))}\b", norm) for kw in FOOTBALL_KEYWORDS)


def _is_big_club_text(text: str) -> bool:
    norm = normalize_text(text)
    return any(re.search(rf"\b{re.escape(normalize_text(c))}\b", norm) for c in BIG_CLUBS)


def _has_non_latin_script(text: str) -> bool:
    """Descarta fontes spam/agregadores com nomes em alfabetos árabe, cirílico, CJK, etc."""
    for ch in text or "":
        code = ord(ch)
        if (
            0x0600 <= code <= 0x06FF  # Arabic
            or 0x0400 <= code <= 0x04FF  # Cyrillic
            or 0x4E00 <= code <= 0x9FFF  # CJK
        ):
            return True
    return False


def _freshness_bonus(dt: Optional[datetime]) -> float:
    if not dt:
        return 1.0
    age_hours = (datetime.now(timezone.utc) - dt).total_seconds() / 3600.0
    if age_hours < 0:
        return 3.0
    if age_hours <= 6:
        return 6.0
    if age_hours <= 16:
        return 4.5
    if age_hours <= 28:
        return 3.0
    if age_hours <= 48:
        return 1.0
    return -4.0


def _score_item(it: Dict[str, Any]) -> Tuple[float, float]:
    """Calcula (charge_score, meme_score) baseado em frescor, humor/ironia, personagens reais e clubes grandes."""
    raw_text = f"{it.get('title', '')} {it.get('summary', '')}"
    norm_text = normalize_text(raw_text)

    fresh = _freshness_bonus(it.get("published_dt"))
    big_club_bonus = 3.5 if _is_big_club_text(raw_text) else 0.0
    people = extract_people_from_text(raw_text)
    people_bonus = min(5.0, len(people) * 2.5)
    lang_bonus = 2.0 if it.get("lang", "pt") == "pt" else 0.0

    low_title = (it.get("title") or "").lower()
    boring_penalty = 0.0
    if any(
        b in low_title
        for b in (
            "onde assistir",
            "palpites",
            "horário e onde",
            "prováveis escalações",
            "mercado da bola 2027",
            "ingressos",
            "série c",
            "série d",
            "sub-17",
            "sub-15",
            "copinha feminina",
        )
    ):
        boring_penalty = -6.0

    charge_score = fresh + big_club_bonus + people_bonus + lang_bonus + boring_penalty
    for kw, pts in CHARGE_HUMOR_SIGNALS:
        if kw in ("'", '"', "“"):
            if kw in raw_text:
                charge_score += pts
        elif normalize_text(kw) in norm_text:
            charge_score += pts

    meme_score = fresh + big_club_bonus + (people_bonus * 0.6) + lang_bonus + boring_penalty
    for kw, pts in MEME_VIRAL_SIGNALS:
        if kw in ("'", '"', "“"):
            if kw in raw_text:
                meme_score += pts
        elif normalize_text(kw) in norm_text:
            meme_score += pts

    bucket = it.get("bucket", "")
    if bucket == "zoeira_web":
        meme_score += 5.0
        charge_score += 1.5
    elif bucket == "aspas_polemicas":
        charge_score += 4.0
        meme_score += 3.5
    elif bucket == "arbitragem_lances":
        charge_score += 4.0
        meme_score += 4.0
    elif bucket == "crise_bastidores":
        charge_score += 4.5
        meme_score += 2.5
    elif bucket == "europa_selecao":
        charge_score += 2.0
        meme_score += 2.0

    if "news.google.com" not in (it.get("url") or ""):
        charge_score += 0.8
        meme_score += 0.8

    return round(charge_score, 2), round(meme_score, 2)


def _fetch_rss_items(
    url: str,
    source_name: str,
    bucket: str,
    filter_football: bool = False,
    lang: str = "pt",
) -> List[Dict[str, Any]]:
    xml_text = fetch_text(url, timeout=12)
    if not xml_text:
        return []
    raw_items = parse_rss_or_atom(xml_text, default_source=source_name)
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(hours=72)
    kept: List[Dict[str, Any]] = []

    for it in raw_items:
        if _has_non_latin_script(it.get("source", "")) or _has_non_latin_script(it.get("title", "")):
            continue
        text = f"{it.get('title', '')} {it.get('summary', '')}"
        if not _is_monetization_safe(text):
            continue
        if _is_non_football(text):
            continue
        if filter_football and not _is_football_related(text):
            continue
        pub_dt = it.get("published_dt")
        if pub_dt and pub_dt < cutoff:
            continue
        it["bucket"] = bucket
        it["lang"] = lang
        it["age"] = format_age_pt(pub_dt)
        kept.append(it)
    return kept


def _is_strict_football_trend(combined_text: str, urls: List[str]) -> bool:
    if _is_non_football(combined_text):
        return False
    # Se algum link do trend é de portal esportivo de futebol, aceita se tiver sinal de futebol
    if any(any(dom in (u or "").lower() for dom in FOOTBALL_PORTAL_DOMAINS) for u in urls):
        return True
    norm = normalize_text(combined_text)
    return any(re.search(rf"\b{re.escape(normalize_text(kw))}\b", norm) for kw in STRICT_FOOTBALL_TREND_TERMS)


def _fetch_google_trends_football() -> List[Dict[str, Any]]:
    """Coleta tendências em tempo real no Google Trends Brasil e filtra estritamente futebol."""
    xml_text = fetch_text(GOOGLE_TRENDS_BR_RSS, timeout=10)
    if not xml_text:
        return []
    raw_items = parse_rss_or_atom(xml_text, default_source="Google Trends BR")
    results: List[Dict[str, Any]] = []

    for it in raw_items:
        news_items = it.get("news_items") or []
        news_text = " ".join(ni.get("title", "") for ni in news_items)
        urls = [ni.get("url", "") for ni in news_items]
        combined = f"{it.get('title', '')} {it.get('summary', '')} {news_text}"
        if not _is_monetization_safe(combined):
            continue
        if not _is_strict_football_trend(combined, urls):
            continue

        top_news = news_items[0] if news_items else {}
        traffic = it.get("approx_traffic") or ""
        link = top_news.get("url") or it.get("url") or ""
        headline = top_news.get("title") or it.get("summary") or ""
        src = top_news.get("source") or "Google Trends BR"

        results.append({
            "term": it["title"],
            "traffic": traffic,
            "headline": truncate(headline, 180),
            "source": src,
            "url": link,
            "age": format_age_pt(it.get("published_dt")),
        })
    return results


def _parse_espn_score(val: Any) -> Optional[int]:
    if val is None or val == "":
        return None
    if isinstance(val, dict):
        val = val.get("value", val.get("displayValue"))
    try:
        return int(float(str(val).strip()))
    except Exception:
        return None


def _extract_espn_url(ev: Dict[str, Any], slug: str) -> str:
    for lk in ev.get("links") or []:
        rels = lk.get("rel") or []
        href = lk.get("href") or ""
        if href and ("summary" in rels or "gamecast" in rels or "match" in href):
            return href
    eid = ev.get("id", "")
    if eid:
        return f"https://www.espn.com.br/futebol/partida/_/jogoId/{eid}"
    return f"https://www.espn.com.br/futebol/liga/_/nome/{slug}"


def _fetch_espn_scoreboard_day(league: Dict[str, Any], day_str: str) -> List[Dict[str, Any]]:
    url = ESPN_SCOREBOARD_URL.format(slug=league["slug"], day=day_str)
    data = fetch_json(url, timeout=10)
    if not data:
        return []
    matches: List[Dict[str, Any]] = []
    for ev in data.get("events") or []:
        comps = ev.get("competitions") or []
        if not comps:
            continue
        comp = comps[0]
        competitors = comp.get("competitors") or []
        if len(competitors) < 2:
            continue
        home = next((c for c in competitors if c.get("homeAway") == "home"), competitors[0])
        away = next((c for c in competitors if c.get("homeAway") == "away"), competitors[1])
        home_name = ((home.get("team") or {}).get("displayName") or "").strip()
        away_name = ((away.get("team") or {}).get("displayName") or "").strip()
        if not home_name or not away_name:
            continue

        status_obj = (comp.get("status") or {}).get("type") or {}
        state = (status_obj.get("state") or "").lower()  # pre, in, post
        completed = bool(status_obj.get("completed")) or state == "post"
        dt = parse_date(ev.get("date") or "")

        hs = _parse_espn_score(home.get("score"))
        as_ = _parse_espn_score(away.get("score"))
        match_url = _extract_espn_url(ev, league["slug"])

        home_big = _is_big_club_text(home_name)
        away_big = _is_big_club_text(away_name)
        is_big = home_big or away_big

        tags: List[str] = []
        if completed and hs is not None and as_ is not None:
            diff = abs(hs - as_)
            total = hs + as_
            if diff >= 3:
                tags.append("GOLEADA")
            elif total >= 5:
                tags.append("CHUVA DE GOLS")
            if home_big and away_big:
                tags.append("JOGO GRANDE")
        elif state == "in":
            tags.append("AO VIVO")

        matches.append({
            "event_id": str(ev.get("id", f"{home_name}_{away_name}_{day_str}")),
            "league": league["name"],
            "priority": league["priority"],
            "home": home_name,
            "away": away_name,
            "home_score": hs,
            "away_score": as_,
            "completed": completed,
            "state": state,
            "dt": dt,
            "url": match_url,
            "is_big": is_big,
            "both_big": home_big and away_big,
            "tags": tags,
        })
    return matches


def _deduplicate_ranked(
    items: List[Dict[str, Any]],
    score_key: str,
    limit: int,
    exclude_titles: Optional[List[str]] = None,
) -> List[Dict[str, Any]]:
    ordered = sorted(
        items,
        key=lambda x: (x.get(score_key, 0.0), 0 if "news.google.com" in (x.get("url") or "") else 1),
        reverse=True,
    )
    kept: List[Dict[str, Any]] = []
    seen_urls = set()
    ref_titles = list(exclude_titles or [])

    for it in ordered:
        url = (it.get("url") or "").strip()
        title = (it.get("title") or "").strip()
        if not title or not url:
            continue
        if url.lower() in seen_urls:
            continue
        if any(are_similar_titles(title, kt) for kt in ref_titles):
            continue
        if any(are_similar_titles(title, k["title"]) for k in kept):
            continue
        seen_urls.add(url.lower())
        kept.append(it)
        if len(kept) >= limit:
            break
    return kept


def collect_humor_buzz() -> Dict[str, Any]:
    """Executa toda a coleta em paralelo e devolve blocos organizados para Charges e Memes."""
    now_utc = datetime.now(timezone.utc)
    day_strings = [
        (now_utc + timedelta(days=offset)).strftime("%Y%m%d")
        for offset in range(-DAYS_BACK, DAYS_AHEAD + 1)
    ]

    all_news: List[Dict[str, Any]] = []
    trends: List[Dict[str, Any]] = []
    seen_events: Dict[str, Dict[str, Any]] = {}

    with ThreadPoolExecutor(max_workers=20) as pool:
        rss_futs = []
        for feed in DIRECT_RSS_FEEDS:
            rss_futs.append(
                pool.submit(
                    _fetch_rss_items,
                    feed["url"],
                    feed["name"],
                    "portal_direto",
                    feed["filter_football"],
                    feed["lang"],
                )
            )
        for hq in HUMOR_QUERIES:
            rss_futs.append(
                pool.submit(
                    _fetch_rss_items,
                    google_news_rss_url(hq["query"]),
                    hq["label"],
                    hq["bucket"],
                    True,
                    "pt",
                )
            )

        trends_fut = pool.submit(_fetch_google_trends_football)
        match_futs = [
            pool.submit(_fetch_espn_scoreboard_day, lg, dstr)
            for lg in ESPN_LEAGUES
            for dstr in day_strings
        ]

        for fut in rss_futs:
            try:
                all_news.extend(fut.result() or [])
            except Exception:
                pass
        try:
            trends = trends_fut.result() or []
        except Exception:
            trends = []
        for mf in match_futs:
            try:
                for m in mf.result() or []:
                    seen_events[m["event_id"]] = m
            except Exception:
                pass

    all_matches = list(seen_events.values())

    for it in all_news:
        cs, ms = _score_item(it)
        it["charge_score"] = cs
        it["meme_score"] = ms

    top_charges = _deduplicate_ranked(all_news, score_key="charge_score", limit=14)
    charge_top_titles = [c["title"] for c in top_charges[4:]]
    top_memes = _deduplicate_ranked(all_news, score_key="meme_score", limit=14, exclude_titles=charge_top_titles)

    recent_matches = [m for m in all_matches if m["completed"] or m["state"] == "in"]
    recent_matches.sort(
        key=lambda m: (
            1 if m["tags"] else 0,
            1 if m["both_big"] else 0,
            1 if m["is_big"] else 0,
            m["priority"],
            m["dt"].timestamp() if m["dt"] else 0,
        ),
        reverse=True,
    )

    upcoming_matches = [m for m in all_matches if m["state"] == "pre" and (m["is_big"] or m["priority"] >= 9)]
    upcoming_matches.sort(
        key=lambda m: (
            0 if m["both_big"] else 1,
            m["dt"].timestamp() if m["dt"] else 9e18,
            -m["priority"],
        )
    )

    return {
        "top_charges": top_charges,
        "top_memes": top_memes,
        "google_trends": trends[:8],
        "recent_matches": recent_matches[:12],
        "upcoming_matches": upcoming_matches[:8],
        "total_raw_items": len(all_news),
    }
