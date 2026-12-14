"""Render README.md, BY_YEAR.md, and docs/papers.json deterministically from data/taxonomy.yaml and data/papers.yaml.

Design principles:
  - Recency + Code-First sorting: Year descending -> Verified Public Code first -> Stars desc -> Venue Tier desc.
  - Zero wall-of-text: compact Markdown tables with 2025-2026 entries open by default and
    2023-2024 foundational entries neatly tucked into collapsible <details> drawers.
  - Dual view: Topic-first (README.md) + Chronological (BY_YEAR.md) + Interactive Web Catalog data (docs/papers.json).
"""

from __future__ import annotations

import datetime as dt
import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
TAXONOMY_PATH = REPO_ROOT / "data" / "taxonomy.yaml"
PAPERS_PATH = REPO_ROOT / "data" / "papers.yaml"
README_PATH = REPO_ROOT / "README.md"
BY_YEAR_PATH = REPO_ROOT / "BY_YEAR.md"
DOCS_JSON_PATH = REPO_ROOT / "docs" / "papers.json"

RECENT_YEAR_CUTOFF = 2025  # 2025+ shown open by default; <=2024 tucked in collapsible drawers
GITHUB_PAGES_URL = "https://sameerakarur-web.github.io/innovation_in_3dgs/"


def slugify(text: str) -> str:
    s = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"[\s]+", "-", s).strip("-")


def escape_md_cell(text: str) -> str:
    return (text or "").replace("|", "\\|").replace("\n", " ").strip()


def sort_key_year_then_code(paper: dict[str, Any]) -> tuple[int, int, int, int, str]:
    """Sort newest year first, then verified public code first within each year."""
    year = int(paper.get("year") or 0)
    has_code = 1 if (paper.get("code_url") or "").strip() else 0
    stars = int(paper.get("stars") or 0)
    v_tier = int(paper.get("venue_tier") or 0)
    name = (paper.get("short_name") or paper.get("title") or "").lower()
    return (-year, -has_code, -stars, -v_tier, name)


def format_links_cell(paper: dict[str, Any]) -> str:
    links: list[str] = []
    if paper.get("code_url"):
        stars = int(paper.get("stars") or 0)
        star_s = f" ★{stars}" if stars > 0 else ""
        links.append(f"**[🛠️ Code{star_s}]({paper['code_url']})**")
    if paper.get("paper_url"):
        links.append(f"[Paper]({paper['paper_url']})")
    if paper.get("project_url"):
        links.append(f"[Project]({paper['project_url']})")
    return " · ".join(links) if links else "—"


def format_tags_cell(paper: dict[str, Any]) -> str:
    tags = paper.get("tags") or []
    return " ".join(f"`{escape_md_cell(t)}`" for t in tags[:3]) if tags else "—"


def format_paper_cell(paper: dict[str, Any], include_summary: bool = False) -> str:
    short = escape_md_cell(paper.get("short_name") or "")
    title = escape_md_cell(paper.get("title") or "")
    if short and short.lower() not in title.lower():
        label = f"**{short}** — {title}"
    else:
        label = f"**{title}**"
    if include_summary and (paper.get("summary") or "").strip():
        summary = escape_md_cell(paper["summary"])
        label += f"<br><sub>{summary}</sub>"
    return label


def render_table(
    items: list[dict[str, Any]],
    *,
    show_category: bool = False,
    cat_titles: dict[str, str] | None = None,
    include_summary: bool = False,
) -> list[str]:
    if show_category:
        lines = [
            "| Year | Paper | Category | Venue | Links |",
            "| :---: | :--- | :--- | :---: | :--- |",
        ]
    else:
        lines = [
            "| Year | Paper | Venue | Links | Tags |",
            "| :---: | :--- | :---: | :--- | :--- |",
        ]

    for p in items:
        year = str(p.get("year") or "—")
        paper_cell = format_paper_cell(p, include_summary=include_summary)
        venue = escape_md_cell(p.get("venue") or f"arXiv {year}")
        links = format_links_cell(p)
        if show_category:
            cat_name = escape_md_cell((cat_titles or {}).get(p.get("category", ""), p.get("category", "")))
            lines.append(f"| {year} | {paper_cell} | {cat_name} | {venue} | {links} |")
        else:
            tags = format_tags_cell(p)
            lines.append(f"| {year} | {paper_cell} | {venue} | {links} | {tags} |")
    return lines


def build_category_lookup(taxonomy: dict[str, Any]) -> tuple[dict[str, str], dict[str, str]]:
    cat_titles: dict[str, str] = {}
    cat_pillars: dict[str, str] = {}
    for pillar in taxonomy.get("pillars", []):
        for cat in pillar.get("categories", []):
            cat_titles[cat["id"]] = cat["title"]
            cat_pillars[cat["id"]] = pillar["title"]
    return cat_titles, cat_pillars


def render_by_year(
    all_active: list[dict[str, Any]],
    cat_titles: dict[str, str],
    last_updated: str,
    output_path: Path = BY_YEAR_PATH,
) -> str:
    by_year: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for p in all_active:
        by_year[int(p.get("year") or 0)].append(p)

    years = sorted(by_year.keys(), reverse=True)
    jump_links = " · ".join(f"[{y} ({len(by_year[y])})](#{y})" for y in years if y > 0)

    lines: list[str] = [
        "# 3D & 4D Gaussian Splatting in Robotics — Chronological Index",
        "",
        f"← [Back to Topic View (`README.md`)](README.md) · [Interactive Searchable Catalog]({GITHUB_PAGES_URL}) · *Updated {last_updated}*",
        "",
        f"**Jump to Year:** {jump_links}",
        "",
    ]

    for y in years:
        if y <= 0:
            continue
        items = sorted(by_year[y], key=sort_key_year_then_code)
        code_cnt = sum(1 for p in items if (p.get("code_url") or "").strip())
        lines.append(f"## {y}")
        lines.append("")
        lines.append(f"*{len(items)} papers ({code_cnt} with public code) — sorted with buildable code repos first.*")
        lines.append("")
        lines.extend(render_table(items, show_category=True, cat_titles=cat_titles, include_summary=(y >= RECENT_YEAR_CUTOFF)))
        lines.append("")

    content = "\n".join(lines).rstrip() + "\n"
    output_path.write_text(content, encoding="utf-8")
    return content


def export_docs_json(
    taxonomy: dict[str, Any],
    all_active: list[dict[str, Any]],
    cat_titles: dict[str, str],
    cat_pillars: dict[str, str],
    last_updated: str,
    output_path: Path = DOCS_JSON_PATH,
) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "last_updated": last_updated,
        "pillars": [
            {
                "id": pil["id"],
                "title": pil["title"],
                "categories": [{"id": c["id"], "title": c["title"]} for c in pil.get("categories", [])],
            }
            for pil in taxonomy.get("pillars", [])
        ],
        "papers": [
            {
                "id": p.get("id", ""),
                "short_name": p.get("short_name", ""),
                "title": p.get("title", ""),
                "year": int(p.get("year") or 0),
                "venue": p.get("venue") or "",
                "venue_tier": int(p.get("venue_tier") or 0),
                "category": p.get("category", ""),
                "category_title": cat_titles.get(p.get("category", ""), p.get("category", "")),
                "pillar": cat_pillars.get(p.get("category", ""), ""),
                "tags": p.get("tags") or [],
                "paper_url": p.get("paper_url") or "",
                "code_url": p.get("code_url") or "",
                "project_url": p.get("project_url") or "",
                "stars": int(p.get("stars") or 0),
                "summary": p.get("summary") or "",
                "tier": p.get("tier", "core"),
                "added_date": str(p.get("added_date") or ""),
            }
            for p in sorted(all_active, key=sort_key_year_then_code)
        ],
    }
    output_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def render_readme(
    taxonomy_path: Path = TAXONOMY_PATH,
    papers_path: Path = PAPERS_PATH,
    output_path: Path = README_PATH,
    by_year_path: Path = BY_YEAR_PATH,
    docs_json_path: Path = DOCS_JSON_PATH,
) -> str:
    with taxonomy_path.open("r", encoding="utf-8") as f:
        taxonomy = yaml.safe_load(f)
    with papers_path.open("r", encoding="utf-8") as f:
        db = yaml.safe_load(f) or {}

    all_active = [p for p in db.get("papers", []) if not p.get("archived")]
    core_papers = [p for p in all_active if p.get("tier", "core") == "core"]
    watchlist_papers = [p for p in all_active if p.get("tier") == "watchlist"]
    with_code = sum(1 for p in all_active if (p.get("code_url") or "").strip())
    recent_all = [p for p in all_active if int(p.get("year") or 0) >= RECENT_YEAR_CUTOFF]
    last_updated = db.get("metadata", {}).get("last_updated") or dt.date.today().isoformat()

    cat_titles, cat_pillars = build_category_lookup(taxonomy)

    # Also generate BY_YEAR.md and docs/papers.json
    render_by_year(all_active, cat_titles, last_updated, output_path=by_year_path)
    export_docs_json(taxonomy, all_active, cat_titles, cat_pillars, last_updated, output_path=docs_json_path)

    year_counts = defaultdict(int)
    for p in all_active:
        year_counts[int(p.get("year") or 0)] += 1
    year_nav = " · ".join(
        f"[{y} ({year_counts[y]})](BY_YEAR.md#{y})"
        for y in sorted(year_counts.keys(), reverse=True)
        if y > 0
    )

    lines: list[str] = [
        '<div align="center">',
        "",
        "# Awesome 3D & 4D Gaussian Splatting in Robotics",
        "",
        "**A fortnightly-monitored, buildable index of 3DGS/4DGS in Robotics & Real-World Capture Advances**",
        "",
        f"![Papers](https://img.shields.io/badge/Papers-{len(all_active)}-2563eb?style=flat-square) "
        f"![2025-2026](https://img.shields.io/badge/2025--2026-{len(recent_all)}-7c3aed?style=flat-square) "
        f"![Public Code](https://img.shields.io/badge/With_Code-{with_code}-059669?style=flat-square) "
        f"![Watchlist](https://img.shields.io/badge/Watchlist-{len(watchlist_papers)}-d97706?style=flat-square) "
        f"![Updated](https://img.shields.io/badge/Updated-{last_updated.replace('-', '--')}-475569?style=flat-square)",
        "",
        f"🔍 **[Interactive Web Catalog (Search & Filter)]({GITHUB_PAGES_URL})** · "
        f"📅 **[Browse by Year (`BY_YEAR.md`)](BY_YEAR.md)** · "
        f"📏 **[Inclusion Criteria](CRITERIA.md)** · "
        f"🤝 **[Contributing](CONTRIBUTING.md)**",
        "",
        "</div>",
        "",
        f"**Browse Chronologically:** {year_nav}",
        "",
        "> **How this list is organized:** Inside every section, papers are sorted **newest year first, then verified public `[🛠️ Code]` first**. "
        "Recent **2025–2026** papers stay open by default, while **2023–2024** foundational papers are neatly collapsed one click away so the page stays fast to scan. "
        "Originally seeded from [zstsandy/Awesome-3D-Gaussian-Splatting-in-Robotics](https://github.com/zstsandy/Awesome-3D-Gaussian-Splatting-in-Robotics) (*arXiv:2410.12262*).",
        "",
    ]

    # Spotlight: Latest 2025-2026 Core Highlights
    recent_core = sorted(
        [p for p in core_papers if int(p.get("year") or 0) >= RECENT_YEAR_CUTOFF],
        key=sort_key_year_then_code,
    )
    if recent_core:
        lines.append(f"## Latest Highlights ({RECENT_YEAR_CUTOFF}–2026)")
        lines.append("")
        lines.append(
            f"*Showing all **{len(recent_core)}** Core papers from {RECENT_YEAR_CUTOFF}–2026 "
            f"(see [Preprint Watchlist](#preprint-watchlist) for {len(watchlist_papers)} recent preprints and "
            f"[`BY_YEAR.md`](BY_YEAR.md) for the full timeline).*"
        )
        lines.append("")
        lines.extend(render_table(recent_core, show_category=True, cat_titles=cat_titles, include_summary=True))
        lines.append("")

    # Compact Quick-Jump Topic Directory
    lines.append("## Topic Directory")
    lines.append("")
    lines.append("| Pillar | Categories (Total / 2025+) |")
    lines.append("| :--- | :--- |")
    for pillar in taxonomy.get("pillars", []):
        cat_links: list[str] = []
        for cat in pillar.get("categories", []):
            cat_core = [p for p in core_papers if p.get("category") == cat["id"]]
            if not cat_core:
                continue
            rec_cnt = sum(1 for p in cat_core if int(p.get("year") or 0) >= RECENT_YEAR_CUTOFF)
            badge = f" ({len(cat_core)} · **{rec_cnt} new**)" if rec_cnt else f" ({len(cat_core)})"
            cat_links.append(f"[{cat['title']}](#{slugify(cat['title'])}){badge}")
        if cat_links:
            lines.append(f"| **{pillar['title']}** | {' · '.join(cat_links)} |")
    lines.append(f"| **Watchlist** | [Preprint Watchlist](#preprint-watchlist) ({len(watchlist_papers)}) |")
    lines.append("")

    # Render Pillars & Categories with Collapsible 2023-2024 Drawers
    for pillar in taxonomy.get("pillars", []):
        lines.append(f"## {pillar['title']}")
        lines.append("")
        lines.append(f"*{pillar['description']}*")
        lines.append("")

        for cat in pillar.get("categories", []):
            cat_items = sorted(
                [p for p in core_papers if p.get("category") == cat["id"]],
                key=sort_key_year_then_code,
            )
            if not cat_items:
                continue

            recent_items = [p for p in cat_items if int(p.get("year") or 0) >= RECENT_YEAR_CUTOFF]
            archive_items = [p for p in cat_items if int(p.get("year") or 0) < RECENT_YEAR_CUTOFF]

            lines.append(f"### {cat['title']}")
            lines.append("")
            lines.append(f"*{cat['description']}*")
            lines.append("")

            if recent_items:
                lines.extend(render_table(recent_items, include_summary=True))
                lines.append("")

            if archive_items:
                code_arch = sum(1 for p in archive_items if (p.get("code_url") or "").strip())
                lines.append("<details>")
                lines.append(
                    f"<summary><strong>2023–2024 Foundational Papers ({len(archive_items)} papers · {code_arch} with code)</strong></summary>"
                )
                lines.append("")
                lines.extend(render_table(archive_items, include_summary=False))
                lines.append("")
                lines.append("</details>")
                lines.append("")

    # Preprint Watchlist
    lines.append("## Preprint Watchlist")
    lines.append("")
    lines.append(
        "*High-signal recent preprints (score 35–54) awaiting peer-reviewed venue acceptance or public code release. "
        "Entries auto-promote to Core upon acceptance/code release and auto-archive after 270 days if unaccepted without code.*"
    )
    lines.append("")
    if not watchlist_papers:
        lines.append("_No active Watchlist preprints._")
    else:
        wl_sorted = sorted(watchlist_papers, key=sort_key_year_then_code)
        lines.extend(render_table(wl_sorted, show_category=True, cat_titles=cat_titles, include_summary=True))
    lines.append("")

    content = "\n".join(lines).rstrip() + "\n"
    output_path.write_text(content, encoding="utf-8")
    return content


if __name__ == "__main__":
    render_readme()
    print(f"Rendered {README_PATH.name}, {BY_YEAR_PATH.name}, and {DOCS_JSON_PATH.relative_to(REPO_ROOT)}.")
