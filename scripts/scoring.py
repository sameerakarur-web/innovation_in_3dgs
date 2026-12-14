"""Deterministic, 100% free rule-based filtering, scoring, and classification engine.

Implements:
  - Stage 1: Dual-Track inclusion (Track A: Robotics, Track B: Core 3DGS/4DGS & Capture)
             + Hard noise exclusions (avatars, portraits, virtual try-on, etc.).
  - Stage 2: 0-100 point deterministic signal score across Venue Authority (35),
             Code & Buildability (25), Relevance Density (20), Early Momentum (20).
  - Code-First Tiering & Watchlist auto-promotion / 270-day auto-expiry.
"""

from __future__ import annotations

import datetime as dt
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

# Core 3DGS / 4DGS anchor terms (must match at least one)
GS_ANCHOR_TERMS = (
    "gaussian splatting",
    "3dgs",
    "4dgs",
    "2dgs",
    "3d gaussian",
    "4d gaussian",
    "2d gaussian",
    "gaussian radiance field",
    "gaussian primitive",
)

# Track A: Robotics & Embodied AI terms
TRACK_A_TERMS = (
    "robot",
    "robotics",
    "slam",
    "manipulation",
    "grasping",
    "grasp",
    "navigation",
    "sim-to-real",
    "sim2real",
    "real-to-sim",
    "real2sim",
    "digital twin",
    "embodied",
    "vla",
    "vision-language-action",
    "world model",
    "policy learning",
    "policy evaluation",
    "imitation learning",
    "reinforcement learning",
    "ros",
    "ros2",
    "moveit",
    "autonomous driving",
    "autonomous navigation",
    "uav",
    "drone",
    "locomotion",
    "active exploration",
    "next-best-view",
    "dexterous",
    "scene graph",
    "odometry",
)

# Track B: Core 3DGS / 4DGS & Capture/System constraint terms
TRACK_B_TERMS = (
    "motion blur",
    "deblur",
    "rolling shutter",
    "defocus",
    "event camera",
    "event-based",
    "neuromorphic",
    "fisheye",
    "wide-angle",
    "omnidirectional",
    "lidar",
    "rgb-d",
    "rgbd",
    "imu",
    "pose-free",
    "sfm-free",
    "colmap-free",
    "feed-forward",
    "sparse-view",
    "sparse view",
    "few-shot",
    "few shot",
    "compression",
    "pruning",
    "quantization",
    "memory efficiency",
    "compact",
    "vram",
    "real-time",
    "surface reconstruction",
    "mesh extraction",
    "signed distance",
    "sdf",
    "collision",
    "physics",
    "deformable",
    "soft-body",
    "large-scale",
    "city-scale",
    "level-of-detail",
    "embedded",
    "jetson",
    "low-light",
    "hdr",
    "illumination",
    "4dgs",
    "4d gaussian",
    "dynamic scene",
)

# Hard noise terms: excluded unless a strong Track A robotics term is also present
NOISE_DOMAINS = (
    "head avatar",
    "human avatar",
    "talking head",
    "facial animation",
    "portrait relighting",
    "virtual try-on",
    "garment",
    "hair reconstruction",
    "clothed human",
    "3d anime",
    "stylized 3d",
    "cartoon",
    "fashion",
)

# Validation cues in abstract indicating empirical robotic/system rigor
VALIDATION_CUES = (
    "real-world",
    "real robot",
    "physical robot",
    "franka",
    "ur5",
    "kuka",
    "unitree",
    "ros",
    "isaac",
    "mujoco",
    "replica",
    "tum",
    "scannet",
    "kitti",
    "waymo",
    "nuscenes",
    "fps",
    "vram",
    "memory",
    "latency",
    "real-time",
    "ablation",
    "benchmark",
    "hardware",
)

TIER1_VENUES = (
    "icra",
    "iros",
    "rss",
    "corl",
    "cvpr",
    "iccv",
    "eccv",
    "neurips",
    "nips",
    "icml",
    "iclr",
    "siggraph",
    "t-ro",
    "tro",
    "ra-l",
    "ral",
    "ijrr",
    "tpami",
    "pami",
    "aaai",
)

TIER2_VENUES = (
    "3dv",
    "wacv",
    "bmvc",
    "i3d",
    "case",
    "icaps",
    "wafr",
    "iser",
    "humanoids",
    "iros workshop",
    "icra workshop",
    "cvprw",
    "iccvw",
    "eccvw",
    "robotics letters",
    "sensors",
    "ieee access",
)

WATCHLIST_MAX_AGE_DAYS = 270  # ~9 months


@dataclass
class ScoreBreakdown:
    passed_gate: bool
    gate_reason: str
    venue_score: int = 0
    venue_tier: int = 0
    code_score: int = 0
    relevance_score: int = 0
    momentum_score: int = 0
    total_score: int = 0
    tier: str = "rejected"  # "core" | "watchlist" | "rejected"
    matched_tracks: list[str] = field(default_factory=list)


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").lower()).strip()


def normalize_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (title or "").lower())


def extract_arxiv_id(text: str) -> str:
    """Extract canonical arXiv ID (e.g., '2503.16710') without version suffix."""
    if not text:
        return ""
    match = re.search(r"(\d{4}\.\d{4,5})(?:v\d+)?", text)
    return match.group(1) if match else ""


def extract_github_url(text: str) -> str:
    if not text:
        return ""
    match = re.search(
        r"https?://(?:www\.)?github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",
        text,
    )
    if not match:
        return ""
    url = match.group(0).rstrip(".,);:]")
    if url.endswith(".git"):
        url = url[:-4]
    return url


def detect_venue_tier(venue: str) -> int:
    v = normalize_text(venue)
    if not v or v in ("arxiv", "preprint", "unknown"):
        return 0
    for kw in TIER1_VENUES:
        if re.search(rf"(?<![a-z0-9]){re.escape(kw)}(?![a-z0-9])", v):
            return 1
    for kw in TIER2_VENUES:
        if re.search(rf"(?<![a-z0-9]){re.escape(kw)}(?![a-z0-9])", v):
            return 2
    # Treat explicit non-arXiv conference/journal strings as Tier 2
    if "arxiv" not in v and any(
        w in v for w in ("proceedings", "conference", "journal", "transactions", "workshop", "letters")
    ):
        return 2
    return 0


def check_relevance_gate(title: str, abstract: str) -> tuple[bool, str, list[str]]:
    full = normalize_text(f"{title} {abstract}")
    if not any(anchor in full for anchor in GS_ANCHOR_TERMS):
        return False, "Missing 3DGS/4DGS anchor term", []

    tracks: list[str] = []
    if any(term in full for term in TRACK_A_TERMS):
        tracks.append("Track A (Robotics)")
    if any(term in full for term in TRACK_B_TERMS):
        tracks.append("Track B (Core/Capture)")

    if not tracks:
        return False, "Matches neither Robotics nor Core/Capture track", []

    # Noise domain rejection unless strongly grounded in robotics (Track A)
    if any(noise in full for noise in NOISE_DOMAINS) and "Track A (Robotics)" not in tracks:
        return False, "Filtered as non-robotics graphics/avatar domain", tracks

    return True, "Passed dual-track gate", tracks


def score_candidate(
    *,
    title: str,
    abstract: str,
    venue: str = "",
    code_url: str = "",
    stars: int = 0,
    pushed_within_180d: bool = False,
    citations: int = 0,
    published_date: str = "",
    hf_daily_paper: bool = False,
    today: dt.date | None = None,
) -> ScoreBreakdown:
    """Compute the deterministic 0-100 signal score and assign Core / Watchlist / Rejected."""
    today = today or dt.date.today()
    passed, reason, tracks = check_relevance_gate(title, abstract)
    if not passed:
        return ScoreBreakdown(passed_gate=False, gate_reason=reason, matched_tracks=tracks)

    # 1. Venue Authority (max 35)
    venue_tier = detect_venue_tier(venue)
    if venue_tier == 1:
        venue_score = 35
    elif venue_tier == 2:
        venue_score = 15
    else:
        venue_score = 0

    # 2. Code & Buildability (max 25)
    has_code = bool(code_url and code_url.strip())
    code_score = 0
    if has_code:
        code_score += 15
        if stars >= 25 or pushed_within_180d:
            code_score += 10

    # 3. Relevance Density (max 20)
    t_norm = normalize_text(title)
    a_norm = normalize_text(abstract)
    relevance_score = 0
    if any(term in t_norm for term in TRACK_A_TERMS + TRACK_B_TERMS):
        relevance_score += 10
    cue_hits = sum(1 for cue in VALIDATION_CUES if cue in a_norm)
    if cue_hits >= 2:
        relevance_score += 10
    elif cue_hits == 1:
        relevance_score += 5

    # 4. Early Momentum (max 20)
    momentum_score = 0
    age_days = 9999
    if published_date:
        try:
            pub = dt.date.fromisoformat(published_date[:10])
            age_days = max(0, (today - pub).days)
        except ValueError:
            pass
    if citations >= 10 or (age_days <= 90 and citations >= 3):
        momentum_score += 10
    if hf_daily_paper:
        momentum_score += 10

    total = venue_score + code_score + relevance_score + momentum_score

    # Tiering rule
    if total >= 55 or (venue_tier == 1 and has_code):
        tier = "core"
    elif total >= 35:
        tier = "watchlist"
    else:
        tier = "rejected"

    return ScoreBreakdown(
        passed_gate=True,
        gate_reason=reason,
        venue_score=venue_score,
        venue_tier=venue_tier,
        code_score=code_score,
        relevance_score=relevance_score,
        momentum_score=momentum_score,
        total_score=total,
        tier=tier,
        matched_tracks=tracks,
    )


def load_taxonomy(taxonomy_path: Path) -> dict[str, Any]:
    with taxonomy_path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def classify_paper(title: str, abstract: str, taxonomy: dict[str, Any]) -> tuple[str, list[str]]:
    """Deterministically assign 1 primary category ID and up to 3 secondary tags."""
    t_norm = normalize_text(title)
    a_norm = normalize_text(abstract)

    best_cat = "static_reconstruction"
    best_score = -1

    for pillar in taxonomy.get("pillars", []):
        for cat in pillar.get("categories", []):
            cat_score = 0
            for kw in cat.get("keywords", []):
                kw_l = kw.lower()
                if kw_l in t_norm:
                    cat_score += 3  # Title matches carry 3x weight
                if kw_l in a_norm:
                    cat_score += 1
            if cat_score > best_score:
                best_score = cat_score
                best_cat = cat["id"]

    # Secondary tags (max 3)
    full = f"{t_norm} {a_norm}"
    tags: list[str] = []
    for tag_name, kws in taxonomy.get("tag_rules", {}).items():
        if any(kw.lower() in full for kw in kws):
            tags.append(tag_name)
        if len(tags) >= 3:
            break

    return best_cat, tags


def build_one_line_summary(abstract: str, max_len: int = 165) -> str:
    """Extract a clean, concise 1-sentence summary from an abstract without an LLM."""
    if not abstract:
        return ""
    cleaned = re.sub(r"\s+", " ", abstract).strip()
    sentences = re.split(r"(?<=[.!?])\s+", cleaned)
    # Prefer the first sentence introducing the proposed method
    for sent in sentences[:4]:
        if re.search(r"\b(we propose|we present|we introduce|this paper|our framework|our method)\b", sent, re.I):
            chosen = sent
            break
    else:
        chosen = sentences[0] if sentences else cleaned

    if len(chosen) <= max_len:
        return chosen
    return chosen[: max_len - 1].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def evaluate_watchlist_lifecycle(paper: dict[str, Any], today: dt.date | None = None) -> str:
    """Return 'promote', 'archive', or 'keep' for an active watchlist paper."""
    if paper.get("tier") != "watchlist" or paper.get("archived"):
        return "keep"

    today = today or dt.date.today()
    has_code = bool((paper.get("code_url") or "").strip())
    venue_tier = int(paper.get("venue_tier") or detect_venue_tier(paper.get("venue", "")))

    # Auto-promote if accepted at a peer-reviewed venue OR verified public code with decent traction
    if venue_tier in (1, 2) or (has_code and int(paper.get("stars") or 0) >= 25):
        return "promote"

    # Auto-archive unaccepted, code-less preprints after WATCHLIST_MAX_AGE_DAYS
    added = paper.get("added_date", "")
    if added and not has_code and venue_tier == 0:
        try:
            added_dt = dt.date.fromisoformat(str(added)[:10])
            if (today - added_dt).days > WATCHLIST_MAX_AGE_DAYS:
                return "archive"
        except ValueError:
            pass

    return "keep"
