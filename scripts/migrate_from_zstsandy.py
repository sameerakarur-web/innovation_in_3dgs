"""Migrate all papers from zstsandy/Awesome-3D-Gaussian-Splatting-in-Robotics into data/papers.yaml.

Usage:
    python3 scripts/migrate_from_zstsandy.py
    python3 scripts/migrate_from_zstsandy.py --local-readme /path/to/README.md
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
from pathlib import Path
from typing import Any

import requests
import yaml

from scoring import (
    classify_paper,
    detect_venue_tier,
    extract_arxiv_id,
    load_taxonomy,
    normalize_title,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
TAXONOMY_PATH = REPO_ROOT / "data" / "taxonomy.yaml"
PAPERS_PATH = REPO_ROOT / "data" / "papers.yaml"
UPSTREAM_RAW_URL = (
    "https://raw.githubusercontent.com/zstsandy/"
    "Awesome-3D-Gaussian-Splatting-in-Robotics/main/README.md"
)

LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
YEAR_RE = re.compile(r"\b(202[0-9])\b")


def fetch_upstream_readme(url: str = UPSTREAM_RAW_URL, timeout: int = 20) -> str:
    resp = requests.get(url, timeout=timeout, headers={"User-Agent": "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"})
    resp.raise_for_status()
    return resp.text


def parse_markdown_papers(markdown_text: str, taxonomy: dict[str, Any]) -> list[dict[str, Any]]:
    """Parse headings and bullet entries from the upstream Awesome-3DGS-in-Robotics README."""
    section_map: dict[str, str] = {
        k.lower(): v for k, v in taxonomy.get("zstsandy_section_map", {}).items()
    }
    current_category = "static_reconstruction"
    parsed: list[dict[str, Any]] = []
    today_str = dt.date.today().isoformat()

    # Merge multi-line bullets (where [[Paper](...)] appears on the following line)
    logical_lines: list[str] = []
    for raw_line in markdown_text.splitlines():
        s = raw_line.strip()
        if not s:
            continue
        if s.startswith("#") or s.startswith("- ") or s.startswith("* "):
            logical_lines.append(s)
        elif logical_lines and (logical_lines[-1].startswith("- ") or logical_lines[-1].startswith("* ")):
            logical_lines[-1] = logical_lines[-1] + " " + s
        else:
            logical_lines.append(s)

    for line in logical_lines:

        # Track section headings
        if line.startswith("#"):
            heading = re.sub(r"^#+\s*", "", line).strip()
            heading_clean = re.sub(r"[^\w\s-]", "", heading).strip().lower()
            for key, cat_id in section_map.items():
                if key in heading_clean:
                    current_category = cat_id
                    break
            continue

        # Only parse bullet lines containing at least one markdown link
        if not (line.startswith("- ") or line.startswith("* ")):
            continue
        links = LINK_RE.findall(line)
        if not links:
            continue

        bullet_body = line[2:].strip()
        paper_url = ""
        code_url = ""
        project_url = ""
        for label, url in links:
            lbl = label.lower().strip()
            if "code" in lbl or "github.com" in url.lower():
                if not code_url and "github.com" in url.lower():
                    code_url = url
                elif "code" in lbl:
                    code_url = url
            if "paper" in lbl or "arxiv" in lbl or "pdf" in lbl or "arxiv.org" in url.lower():
                if not paper_url:
                    paper_url = url
            elif "project" in lbl or "page" in lbl or "homepage" in lbl:
                project_url = url

        # Fallback: first non-code link as paper_url
        if not paper_url:
            for _, url in links:
                if url != code_url:
                    paper_url = url
                    break

        # Strip markdown links to parse ShortName: "Title", Venue.
        text_only = re.sub(r"\[\s*\]", "", LINK_RE.sub("", bullet_body)).strip()
        text_only = re.sub(r"\*\*", "", text_only).strip(" .;-")

        short_name = ""
        title = ""
        venue = "arXiv"

        quoted = re.search(r'"([^"]+)"', text_only)
        if quoted:
            title = quoted.group(1).strip()
            before = text_only[: quoted.start()].strip(" :,-")
            after = text_only[quoted.end() :].strip(" ,.-")
            short_name = before if before else title.split(":")[0][:32]
            if after:
                venue = after.split(".")[0].strip(" *")
        else:
            # Fallback format: ShortName: Title, Venue
            parts = text_only.split(":", 1)
            if len(parts) == 2 and len(parts[0]) <= 36:
                short_name = parts[0].strip()
                rest = parts[1].strip()
            else:
                rest = text_only
                short_name = text_only.split(",")[0][:32].strip()
            if "," in rest:
                title, venue = [p.strip() for p in rest.rsplit(",", 1)]
            else:
                title = rest

        if not title or len(title) < 5:
            continue

        year_match = YEAR_RE.search(venue) or YEAR_RE.search(text_only)
        arxiv_id = extract_arxiv_id(paper_url) or extract_arxiv_id(text_only)
        if year_match:
            year = int(year_match.group(1))
        elif arxiv_id:
            year = 2000 + int(arxiv_id[:2])
        else:
            year = 2024

        entry_id = arxiv_id or f"zstsandy-{normalize_title(title)[:40]}"
        venue_tier = detect_venue_tier(venue)
        _, tags = classify_paper(title, "", taxonomy)

        parsed.append(
            {
                "id": entry_id,
                "short_name": short_name or title[:28],
                "title": title,
                "year": year,
                "venue": venue or "arXiv",
                "venue_tier": venue_tier,
                "category": current_category,
                "tags": tags,
                "paper_url": paper_url,
                "code_url": code_url,
                "project_url": project_url,
                "stars": 0,
                "summary": "",
                "tier": "core",  # Legacy curated entries enter Core directly
                "added_date": today_str,
                "source": "zstsandy-migration",
                "archived": False,
            }
        )

    return parsed


def merge_into_papers_yaml(
    new_entries: list[dict[str, Any]], papers_path: Path = PAPERS_PATH
) -> tuple[int, int]:
    if papers_path.exists():
        with papers_path.open("r", encoding="utf-8") as f:
            db = yaml.safe_load(f) or {}
    else:
        db = {"metadata": {"schema_version": "1.0"}, "papers": []}

    existing: list[dict[str, Any]] = db.get("papers", [])
    by_id = {str(p.get("id", "")).lower(): p for p in existing if p.get("id")}
    by_title = {normalize_title(p.get("title", "")): p for p in existing if p.get("title")}

    added = 0
    updated = 0

    for item in new_entries:
        key_id = str(item["id"]).lower()
        key_title = normalize_title(item["title"])
        match = by_id.get(key_id) or by_title.get(key_title)
        if match:
            # Fill in missing code/project links without overwriting manual edits
            changed = False
            for field in ("code_url", "project_url", "paper_url"):
                if not match.get(field) and item.get(field):
                    match[field] = item[field]
                    changed = True
            if changed:
                updated += 1
        else:
            existing.append(item)
            by_id[key_id] = item
            by_title[key_title] = item
            added += 1

    db.setdefault("metadata", {})["last_updated"] = dt.date.today().isoformat()
    db["papers"] = existing

    with papers_path.open("w", encoding="utf-8") as f:
        yaml.safe_dump(db, f, sort_keys=False, allow_unicode=True, width=110)

    return added, updated


def main() -> None:
    parser = argparse.ArgumentParser(description="Migrate zstsandy Awesome-3DGS-in-Robotics README.")
    parser.add_argument("--local-readme", type=Path, help="Read README from local file instead of GitHub.")
    args = parser.parse_args()

    taxonomy = load_taxonomy(TAXONOMY_PATH)
    if args.local_readme:
        md_text = args.local_readme.read_text(encoding="utf-8")
    else:
        print(f"Fetching {UPSTREAM_RAW_URL} ...")
        md_text = fetch_upstream_readme()

    parsed = parse_markdown_papers(md_text, taxonomy)
    added, updated = merge_into_papers_yaml(parsed)
    print(f"Parsed {len(parsed)} entries: {added} added, {updated} enriched in {PAPERS_PATH}.")


if __name__ == "__main__":
    main()
