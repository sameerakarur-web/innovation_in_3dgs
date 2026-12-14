"""100% Free, Rule-Based Fortnightly Research Monitor & 2025-2026 Backfill Engine.

Data sources (zero paid API keys required):
  1. arXiv API (cs.RO + cs.CV dual-track queries)
  2. OpenAlex API (venue confirmation, DOI, citation counts)
  3. Hugging Face Daily Papers API (community momentum signal)
  4. GitHub Search API (discover public code repos by arXiv ID + star/commit freshness)

Usage:
  # Standard fortnightly run (16-day lookback for overlap safety)
  python3 scripts/monitor.py --days 16 --refresh-watchlist

  # One-time 2025-2026 backfill
  python3 scripts/monitor.py --backfill-from 2025-01-01 --max-results 250

  # Dry run (no writes to data/papers.yaml)
  python3 scripts/monitor.py --days 16 --dry-run
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import time
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import requests
import yaml

from scoring import (
    build_one_line_summary,
    classify_paper,
    detect_venue_tier,
    evaluate_watchlist_lifecycle,
    extract_arxiv_id,
    extract_github_url,
    load_taxonomy,
    normalize_title,
    score_candidate,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
TAXONOMY_PATH = REPO_ROOT / "data" / "taxonomy.yaml"
PAPERS_PATH = REPO_ROOT / "data" / "papers.yaml"
REJECTED_PATH = REPO_ROOT / "data" / "rejected_log.json"
PR_SUMMARY_PATH = REPO_ROOT / "pr_summary.md"

ARXIV_API = "http://export.arxiv.org/api/query"
OPENALEX_API = "https://api.openalex.org/works"
HF_DAILY_API = "https://huggingface.co/api/daily_papers"
GITHUB_SEARCH_API = "https://api.github.com/search/repositories"

# Dual-track arXiv queries covering Robotics Applications + Core 3DGS/4DGS & Capture
ARXIV_QUERIES = [
    '(cat:cs.RO OR cat:cs.CV) AND (all:"gaussian splatting" OR all:"3DGS" OR all:"4DGS") '
    'AND (all:robotics OR all:SLAM OR all:manipulation OR all:navigation OR all:"real-to-sim" OR all:"sim-to-real" OR all:VLA OR all:"digital twin")',
    '(cat:cs.RO OR cat:cs.CV) AND (all:"gaussian splatting" OR all:"3DGS" OR all:"4DGS") '
    'AND (all:"motion blur" OR all:"rolling shutter" OR all:"event camera" OR all:fisheye OR all:LiDAR OR all:"pose-free" OR all:"sparse-view" OR all:compression OR all:pruning OR all:"surface reconstruction")',
]


def _github_headers() -> dict[str, str]:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"}
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def fetch_hf_daily_arxiv_ids() -> set[str]:
    """Fetch recent Hugging Face Daily Papers arXiv IDs as a free momentum signal."""
    ids: set[str] = set()
    try:
        resp = requests.get(HF_DAILY_API, timeout=15, headers={"User-Agent": "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"})
        if resp.ok:
            for item in resp.json():
                paper = item.get("paper", {})
                aid = extract_arxiv_id(str(paper.get("id", "")))
                if aid:
                    ids.add(aid)
    except requests.RequestException:
        pass
    return ids


def fetch_arxiv_candidates(since_date: dt.date, max_results_per_query: int = 100) -> list[dict[str, Any]]:
    """Query arXiv API politely across both tracks and filter by publication date."""
    ns = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    seen: dict[str, dict[str, Any]] = {}

    for query in ARXIV_QUERIES:
        params = {
            "search_query": query,
            "start": 0,
            "max_results": max_results_per_query,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
        }
        url = f"{ARXIV_API}?{urllib.parse.urlencode(params)}"
        try:
            resp = requests.get(url, timeout=30, headers={"User-Agent": "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"})
            resp.raise_for_status()
        except requests.RequestException as exc:
            print(f"[warn] arXiv fetch failed: {exc}")
            continue

        root = ET.fromstring(resp.text)
        for entry in root.findall("atom:entry", ns):
            raw_id = entry.findtext("atom:id", default="", namespaces=ns)
            arxiv_id = extract_arxiv_id(raw_id)
            if not arxiv_id or arxiv_id in seen:
                continue

            published = (entry.findtext("atom:published", default="", namespaces=ns) or "")[:10]
            try:
                pub_dt = dt.date.fromisoformat(published)
            except ValueError:
                continue
            if pub_dt < since_date:
                continue

            title = " ".join((entry.findtext("atom:title", default="", namespaces=ns) or "").split())
            abstract = " ".join((entry.findtext("atom:summary", default="", namespaces=ns) or "").split())
            comment = " ".join((entry.findtext("arxiv:comment", default="", namespaces=ns) or "").split())
            code_url = extract_github_url(f"{abstract} {comment}")

            seen[arxiv_id] = {
                "id": arxiv_id,
                "title": title,
                "abstract": abstract,
                "comment": comment,
                "published_date": published,
                "year": pub_dt.year,
                "paper_url": f"https://arxiv.org/abs/{arxiv_id}",
                "code_url": code_url,
            }
        time.sleep(3.0)  # arXiv polite rate limit

    return list(seen.values())


def enrich_with_openalex(arxiv_id: str, title: str) -> dict[str, Any]:
    """Query free OpenAlex API for confirmed publication venue and citation count."""
    info = {"venue": "", "citations": 0}
    try:
        # Search by arXiv DOI prefix first (10.48550/arXiv.<id>)
        doi_url = f"{OPENALEX_API}/https://doi.org/10.48550/arXiv.{arxiv_id}"
        resp = requests.get(doi_url, timeout=12, headers={"User-Agent": "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"})
        data = resp.json() if resp.ok else None

        if not data or "id" not in data:
            search_resp = requests.get(
                OPENALEX_API,
                params={"search": title, "per-page": 1},
                timeout=12,
                headers={"User-Agent": "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"},
            )
            if search_resp.ok:
                results = search_resp.json().get("results", [])
                if results and normalize_title(results[0].get("title", "")) == normalize_title(title):
                    data = results[0]

        if data:
            info["citations"] = int(data.get("cited_by_count") or 0)
            loc = data.get("primary_location") or {}
            source = loc.get("source") or {}
            venue_name = source.get("display_name") or ""
            if venue_name and "arxiv" not in venue_name.lower():
                info["venue"] = venue_name
    except requests.RequestException:
        pass
    return info


_GITHUB_RATE_LIMITED = False


def enrich_with_github(arxiv_id: str, existing_code_url: str = "") -> dict[str, Any]:
    """Verify public code repo, star count, and recent commit activity via GitHub API."""
    global _GITHUB_RATE_LIMITED
    info = {"code_url": existing_code_url, "stars": 0, "pushed_within_180d": False}
    if _GITHUB_RATE_LIMITED:
        return info
    headers = _github_headers()
    has_token = bool(os.getenv("GITHUB_TOKEN"))
    today = dt.date.today()

    try:
        repo_data = None
        if existing_code_url and "github.com/" in existing_code_url:
            slug = existing_code_url.split("github.com/", 1)[1].strip("/")
            parts = slug.split("/")
            if len(parts) >= 2:
                r = requests.get(f"https://api.github.com/repos/{parts[0]}/{parts[1]}", headers=headers, timeout=8)
                if r.status_code in (403, 429):
                    _GITHUB_RATE_LIMITED = True
                    return info
                if r.ok:
                    repo_data = r.json()

        # Only use GitHub Search API when authenticated (GitHub Actions provides GITHUB_TOKEN)
        if repo_data is None and arxiv_id and has_token:
            r = requests.get(
                GITHUB_SEARCH_API,
                params={"q": f'"{arxiv_id}" in:readme,description', "sort": "stars", "per_page": 1},
                headers=headers,
                timeout=8,
            )
            if r.status_code in (403, 429):
                _GITHUB_RATE_LIMITED = True
                return info
            if r.ok:
                items = r.json().get("items", [])
                if items:
                    repo_data = items[0]
                    info["code_url"] = repo_data.get("html_url", "")

        if repo_data:
            info["stars"] = int(repo_data.get("stargazers_count") or 0)
            pushed = (repo_data.get("pushed_at") or "")[:10]
            if pushed:
                try:
                    info["pushed_within_180d"] = (today - dt.date.fromisoformat(pushed)).days <= 180
                except ValueError:
                    pass
    except requests.RequestException:
        pass

    return info


def infer_short_name(title: str) -> str:
    if ":" in title:
        prefix = title.split(":", 1)[0].strip()
        if 2 <= len(prefix) <= 32:
            return prefix
    words = title.split()
    return " ".join(words[:4])


def write_pr_summary(
    added_core: list[dict[str, Any]],
    added_watchlist: list[dict[str, Any]],
    promoted: list[dict[str, Any]],
    archived: list[dict[str, Any]],
    rejected_count: int,
    since_date: dt.date,
) -> None:
    lines = [
        f"## Fortnightly Research Digest (since {since_date.isoformat()})",
        "",
        f"- **New Core Candidates:** {len(added_core)}",
        f"- **New Watchlist Candidates:** {len(added_watchlist)}",
        f"- **Promoted from Watchlist → Core:** {len(promoted)}",
        f"- **Archived Stale Watchlist (>270d, no code/venue):** {len(archived)}",
        f"- **Filtered Below Threshold (<35 pts):** {rejected_count} (logged in `data/rejected_log.json`)",
        "",
    ]

    if added_core:
        lines.extend(["### New Core List Candidates", "", "| Paper | Venue | Category | Code | Score |", "| :--- | :--- | :--- | :---: | :---: |"])
        for p in added_core:
            code_str = f"[Code]({p['code_url']})" if p.get("code_url") else "—"
            lines.append(
                f"| [{p['short_name']}]({p['paper_url']}): {p['title']} | {p['venue']} | `{p['category']}` | {code_str} | {p.get('_score', '')} |"
            )
        lines.append("")

    if added_watchlist:
        lines.extend(["### New Preprint Watchlist Candidates", "", "| Paper | Category | Code | Score |", "| :--- | :--- | :---: | :---: |"])
        for p in added_watchlist:
            code_str = f"[Code]({p['code_url']})" if p.get("code_url") else "—"
            lines.append(
                f"| [{p['short_name']}]({p['paper_url']}): {p['title']} | `{p['category']}` | {code_str} | {p.get('_score', '')} |"
            )
        lines.append("")

    if promoted:
        lines.append("### Promoted Watchlist → Core")
        for p in promoted:
            lines.append(f"- **{p['short_name']}** ({p['venue']}) — {p['paper_url']}")
        lines.append("")

    if archived:
        lines.append("### Archived Expired Watchlist Entries")
        for p in archived:
            lines.append(f"- ~~{p['short_name']}~~ (added {p.get('added_date', 'unknown')})")
        lines.append("")

    PR_SUMMARY_PATH.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="100% free rule-based 3DGS/4DGS robotics monitor.")
    parser.add_argument("--days", type=int, default=16, help="Lookback window in days (default: 16).")
    parser.add_argument("--backfill-from", type=str, default="", help="YYYY-MM-DD start date for backfill.")
    parser.add_argument("--max-results", type=int, default=100, help="Max arXiv results per query.")
    parser.add_argument("--refresh-watchlist", action="store_true", help="Re-check Watchlist items for code/venue/expiry.")
    parser.add_argument("--dry-run", action="store_true", help="Do not write changes to data/papers.yaml.")
    args = parser.parse_args()

    today = dt.date.today()
    since_date = dt.date.fromisoformat(args.backfill_from) if args.backfill_from else today - dt.timedelta(days=args.days)

    taxonomy = load_taxonomy(TAXONOMY_PATH)
    with PAPERS_PATH.open("r", encoding="utf-8") as f:
        db = yaml.safe_load(f) or {"metadata": {}, "papers": []}

    papers: list[dict[str, Any]] = db.get("papers", [])
    by_id = {str(p.get("id", "")).lower(): p for p in papers if p.get("id")}
    by_title = {normalize_title(p.get("title", "")): p for p in papers if p.get("title")}

    promoted: list[dict[str, Any]] = []
    archived: list[dict[str, Any]] = []

    # 1. Refresh Watchlist entries (auto-promote or auto-archive)
    if args.refresh_watchlist:
        for p in papers:
            if p.get("tier") != "watchlist" or p.get("archived"):
                continue
            aid = extract_arxiv_id(str(p.get("id", "")))
            if aid:
                oa = enrich_with_openalex(aid, p.get("title", ""))
                if oa["venue"] and detect_venue_tier(oa["venue"]) > int(p.get("venue_tier") or 0):
                    p["venue"] = f"{oa['venue']} {p.get('year', today.year)}".strip()
                    p["venue_tier"] = detect_venue_tier(oa["venue"])
                gh = enrich_with_github(aid, p.get("code_url", ""))
                if gh["code_url"]:
                    p["code_url"] = gh["code_url"]
                    p["stars"] = gh["stars"]

            action = evaluate_watchlist_lifecycle(p, today=today)
            if action == "promote":
                p["tier"] = "core"
                promoted.append(p)
            elif action == "archive":
                p["archived"] = True
                archived.append(p)

    # 2. Fetch & score new candidates
    hf_ids = fetch_hf_daily_arxiv_ids()
    candidates = fetch_arxiv_candidates(since_date=since_date, max_results_per_query=args.max_results)
    print(f"Fetched {len(candidates)} candidate arXiv papers since {since_date.isoformat()}.")

    added_core: list[dict[str, Any]] = []
    added_watchlist: list[dict[str, Any]] = []
    rejected_log: list[dict[str, Any]] = []

    for c in candidates:
        aid = c["id"]
        norm_t = normalize_title(c["title"])
        if aid.lower() in by_id or norm_t in by_title:
            continue

        # Combine venue clues from arXiv comment + OpenAlex
        oa = enrich_with_openalex(aid, c["title"])
        venue_raw = oa["venue"] or c.get("comment", "")
        venue_tier = detect_venue_tier(venue_raw)
        venue_display = oa["venue"] if oa["venue"] else (f"arXiv {c['year']}" if venue_tier == 0 else venue_raw[:48])

        gh = enrich_with_github(aid, c.get("code_url", ""))
        breakdown = score_candidate(
            title=c["title"],
            abstract=c["abstract"],
            venue=venue_raw,
            code_url=gh["code_url"],
            stars=gh["stars"],
            pushed_within_180d=gh["pushed_within_180d"],
            citations=oa["citations"],
            published_date=c["published_date"],
            hf_daily_paper=(aid in hf_ids),
            today=today,
        )

        if breakdown.tier == "rejected":
            rejected_log.append(
                {
                    "id": aid,
                    "title": c["title"],
                    "score": breakdown.total_score,
                    "reason": breakdown.gate_reason,
                    "date": today.isoformat(),
                }
            )
            continue

        category, tags = classify_paper(c["title"], c["abstract"], taxonomy)
        entry = {
            "id": aid,
            "short_name": infer_short_name(c["title"]),
            "title": c["title"],
            "year": c["year"],
            "venue": venue_display,
            "venue_tier": breakdown.venue_tier,
            "category": category,
            "tags": tags,
            "paper_url": c["paper_url"],
            "code_url": gh["code_url"],
            "project_url": "",
            "stars": gh["stars"],
            "summary": build_one_line_summary(c["abstract"]),
            "tier": breakdown.tier,
            "added_date": today.isoformat(),
            "source": "monitor",
            "archived": False,
        }

        record_with_score = {**entry, "_score": breakdown.total_score}
        if breakdown.tier == "core":
            added_core.append(record_with_score)
        else:
            added_watchlist.append(record_with_score)

        papers.append(entry)
        by_id[aid.lower()] = entry
        by_title[norm_t] = entry

    write_pr_summary(added_core, added_watchlist, promoted, archived, len(rejected_log), since_date)

    if not args.dry_run:
        db.setdefault("metadata", {})["last_updated"] = today.isoformat()
        db["papers"] = papers
        with PAPERS_PATH.open("w", encoding="utf-8") as f:
            yaml.safe_dump(db, f, sort_keys=False, allow_unicode=True, width=110)

        with REJECTED_PATH.open("w", encoding="utf-8") as f:
            json.dump(
                {"last_run": today.isoformat(), "rejected_candidates": rejected_log[:200]},
                f,
                indent=2,
            )

    print(
        f"Done ({'DRY RUN' if args.dry_run else 'SAVED'}): "
        f"+{len(added_core)} core, +{len(added_watchlist)} watchlist, "
        f"{len(promoted)} promoted, {len(archived)} archived, {len(rejected_log)} rejected."
    )


if __name__ == "__main__":
    main()
