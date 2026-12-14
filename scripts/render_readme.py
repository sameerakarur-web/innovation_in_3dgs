"""Render README.md deterministically from data/taxonomy.yaml and data/papers.yaml.

Enforces Code-First sorting within every category:
  1. Papers with verified public [Code] appear first (sorted by year desc, stars desc, title).
  2. Papers without public code follow (sorted by year desc, venue_tier desc, title).
  3. Active Preprint Watchlist entries appear in a dedicated section at the bottom.
"""

from __future__ import annotations

import datetime as dt
import re
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
TAXONOMY_PATH = REPO_ROOT / "data" / "taxonomy.yaml"
PAPERS_PATH = REPO_ROOT / "data" / "papers.yaml"
README_PATH = REPO_ROOT / "README.md"


def slugify(text: str) -> str:
    s = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"[\s]+", "-", s).strip("-")


def sort_key_code_first(paper: dict[str, Any]) -> tuple[int, int, int, int, str]:
    has_code = 1 if (paper.get("code_url") or "").strip() else 0
    year = int(paper.get("year") or 0)
    stars = int(paper.get("stars") or 0)
    v_tier = int(paper.get("venue_tier") or 0)
    # Negate numeric fields for descending order; prioritize verified code first
    return (-has_code, -year, -stars, -v_tier, (paper.get("short_name") or paper.get("title") or "").lower())


def format_paper_bullet(paper: dict[str, Any]) -> str:
    short = paper.get("short_name") or paper.get("title", "")[:28]
    title = paper.get("title", "")
    venue = paper.get("venue") or f"arXiv {paper.get('year', '')}".strip()

    links: list[str] = []
    if paper.get("paper_url"):
        links.append(f"[[Paper]]({paper['paper_url']})")
    if paper.get("code_url"):
        stars = int(paper.get("stars") or 0)
        star_suffix = f" ★{stars}" if stars > 0 else ""
        links.append(f"**[[Code{star_suffix}]]({paper['code_url']})**")
    if paper.get("project_url"):
        links.append(f"[[Project]]({paper['project_url']})")

    tags = paper.get("tags") or []
    tag_str = " " + " ".join(f"`{t}`" for t in tags) if tags else ""
    code_icon = "🛠️ " if (paper.get("code_url") or "").strip() else "📄 "

    line = f"- {code_icon}**{short}**: \"{title}\", *{venue}*. {' '.join(links)}{tag_str}"
    summary = (paper.get("summary") or "").strip()
    if summary:
        line += f"\n  - {summary}"
    return line


def render_readme(
    taxonomy_path: Path = TAXONOMY_PATH,
    papers_path: Path = PAPERS_PATH,
    output_path: Path = README_PATH,
) -> str:
    with taxonomy_path.open("r", encoding="utf-8") as f:
        taxonomy = yaml.safe_load(f)
    with papers_path.open("r", encoding="utf-8") as f:
        db = yaml.safe_load(f) or {}

    all_active = [p for p in db.get("papers", []) if not p.get("archived")]
    core_papers = [p for p in all_active if p.get("tier", "core") == "core"]
    watchlist_papers = [p for p in all_active if p.get("tier") == "watchlist"]
    with_code = sum(1 for p in all_active if (p.get("code_url") or "").strip())
    last_updated = db.get("metadata", {}).get("last_updated") or dt.date.today().isoformat()

    lines: list[str] = [
        "# Awesome 3D & 4D Gaussian Splatting in Robotics",
        "",
        f"![Total Papers](https://img.shields.io/badge/Papers-{len(all_active)}-blue) "
        f"![Core](https://img.shields.io/badge/Core-{len(core_papers)}-brightgreen) "
        f"![Public Code](https://img.shields.io/badge/With_Code-{with_code}-orange) "
        f"![Watchlist](https://img.shields.io/badge/Watchlist-{len(watchlist_papers)}-yellow) "
        f"![Last Updated](https://img.shields.io/badge/Updated-{last_updated.replace('-', '--')}-lightgrey)",
        "",
        "A living, fortnightly-monitored collection of **3D & 4D Gaussian Splatting** research for **robotics** "
        "and **real-world capture/system advances** (motion blur, rolling shutter, event/fisheye cameras, pose-free initialization, "
        "surface geometry, memory efficiency, and real-time deployment).",
        "",
        "> **Attribution:** Originally seeded from [zstsandy/Awesome-3D-Gaussian-Splatting-in-Robotics]"
        "(https://github.com/zstsandy/Awesome-3D-Gaussian-Splatting-in-Robotics) (Zhu et al., *arXiv:2410.12262*) "
        "and expanded with an automated, 100% free rule-based monitoring pipeline. "
        "See [`CRITERIA.md`](CRITERIA.md) for the scoring rubric and [`CONTRIBUTING.md`](CONTRIBUTING.md) for local setup.",
        "",
        "**Legend:** 🛠️ Verified Public Code (sorted first in every section) · 📄 Paper / Preprint only",
        "",
        "## Table of Contents",
        "",
    ]

    # Build TOC
    for pillar in taxonomy.get("pillars", []):
        lines.append(f"- [{pillar['title']}](#{slugify(pillar['title'])})")
        for cat in pillar.get("categories", []):
            count = sum(1 for p in core_papers if p.get("category") == cat["id"])
            lines.append(f"  - [{cat['title']}](#{slugify(cat['title'])}) ({count})")
    lines.append(f"- [Preprint Watchlist](#preprint-watchlist) ({len(watchlist_papers)})")
    lines.append("")

    # Render Core Pillars & Categories
    for pillar in taxonomy.get("pillars", []):
        lines.append(f"## {pillar['title']}")
        lines.append("")
        lines.append(f"*{pillar['description']}*")
        lines.append("")

        for cat in pillar.get("categories", []):
            cat_items = sorted(
                [p for p in core_papers if p.get("category") == cat["id"]],
                key=sort_key_code_first,
            )
            lines.append(f"### {cat['title']}")
            lines.append("")
            lines.append(f"*{cat['description']}*")
            lines.append("")
            if not cat_items:
                lines.append("_No core entries yet — run `migrate_from_zstsandy.py` or `monitor.py --backfill-from 2025-01-01`._")
            else:
                for p in cat_items:
                    lines.append(format_paper_bullet(p))
            lines.append("")

    # Render Preprint Watchlist
    lines.append("## Preprint Watchlist")
    lines.append("")
    lines.append(
        "*High-signal recent preprints (score 35–54) awaiting venue acceptance or public code release. "
        "Entries auto-promote to the Core List upon acceptance/code release and auto-archive after 270 days if unaccepted without code.*"
    )
    lines.append("")
    if not watchlist_papers:
        lines.append("_No active Watchlist preprints._")
    else:
        for p in sorted(watchlist_papers, key=sort_key_code_first):
            lines.append(format_paper_bullet(p))
    lines.append("")

    content = "\n".join(lines).rstrip() + "\n"
    output_path.write_text(content, encoding="utf-8")
    return content


if __name__ == "__main__":
    render_readme()
    print(f"Rendered {README_PATH} successfully.")
