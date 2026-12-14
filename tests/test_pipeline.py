"""Unit and integration tests for scoring, migration parsing, Watchlist lifecycle, and multi-view rendering."""

from __future__ import annotations

import datetime as dt
import json
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from migrate_from_zstsandy import parse_markdown_papers  # noqa: E402
from render_readme import BY_YEAR_PATH, DOCS_JSON_PATH, render_readme, sort_key_year_then_code  # noqa: E402
from scoring import (  # noqa: E402
    classify_paper,
    evaluate_watchlist_lifecycle,
    load_taxonomy,
    score_candidate,
)


class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.taxonomy = load_taxonomy(REPO_ROOT / "data" / "taxonomy.yaml")

    def test_track_a_robotics_core_score(self) -> None:
        res = score_candidate(
            title="SplatNav: Safe Real-Time Robot Navigation in 3D Gaussian Splatting Maps",
            abstract="We evaluate our real-world robot navigation planner with ROS nodes at 25 Hz on physical hardware.",
            venue="ICRA 2025",
            code_url="https://github.com/example/splatnav",
            stars=120,
            pushed_within_180d=True,
            citations=15,
            published_date="2025-03-01",
            today=dt.date(2026, 12, 14),
        )
        self.assertTrue(res.passed_gate)
        self.assertEqual(res.tier, "core")
        self.assertGreaterEqual(res.total_score, 80)

    def test_track_b_capture_constraints_pass(self) -> None:
        res = score_candidate(
            title="Event-GS: 3D Gaussian Splatting from Event Camera Streams under Motion Blur",
            abstract="Our method reconstructs sharp scenes from neuromorphic event cameras at real-time FPS with low VRAM.",
            venue="arXiv 2026",
            code_url="https://github.com/example/event-gs",
            stars=40,
            pushed_within_180d=True,
            citations=2,
            published_date="2026-11-01",
            today=dt.date(2026, 12, 14),
        )
        self.assertTrue(res.passed_gate)
        self.assertIn("Track B (Core/Capture)", res.matched_tracks)
        self.assertEqual(res.tier, "watchlist")
        cat, tags = classify_paper(
            "Event-GS: 3D Gaussian Splatting from Event Camera Streams under Motion Blur",
            "neuromorphic event camera motion blur",
            self.taxonomy,
        )
        self.assertIn(cat, ("capture_sensors", "capture_motion_blur"))
        self.assertIn("Event-Camera", tags)

    def test_noise_domain_rejected(self) -> None:
        res = score_candidate(
            title="GaussianHead: Photorealistic 3D Head Avatar and Talking Head Synthesis",
            abstract="We build a relightable portrait and hair reconstruction pipeline with 3D Gaussian Splatting.",
            venue="CVPR 2025",
            code_url="https://github.com/example/head-avatar",
            stars=500,
        )
        self.assertFalse(res.passed_gate)
        self.assertEqual(res.tier, "rejected")

    def test_watchlist_auto_promote_and_archive(self) -> None:
        today = dt.date(2026, 12, 14)
        accepted = {"tier": "watchlist", "venue": "IROS 2026", "venue_tier": 1, "code_url": "", "added_date": "2026-06-01"}
        self.assertEqual(evaluate_watchlist_lifecycle(accepted, today=today), "promote")

        stale = {"tier": "watchlist", "venue": "arXiv 2025", "venue_tier": 0, "code_url": "", "added_date": "2025-11-01"}
        self.assertEqual(evaluate_watchlist_lifecycle(stale, today=today), "archive")

        fresh = {"tier": "watchlist", "venue": "arXiv 2026", "venue_tier": 0, "code_url": "", "added_date": "2026-10-01"}
        self.assertEqual(evaluate_watchlist_lifecycle(fresh, today=today), "keep")

    def test_zstsandy_migration_parser(self) -> None:
        sample_md = """
## Advance of 3DGS in Robotics
### Motion-Blurred
- BAD-Gaussians: "BAD-Gaussians: Bundle Adjusted Deblur Gaussian Splatting", ECCV 2024. [Paper](https://arxiv.org/abs/2403.11831) [Code](https://github.com/WU-CVGL/BAD-Gaussians)
### Memery Efficiency
- Compact-3DGS: "Compact 3D Gaussian Representation for Radiance Field", CVPR 2024. [Paper](https://arxiv.org/abs/2311.13681) [Code](https://github.com/maincold2/Compact-3DGS) [Project Page](https://maincold2.github.io/c3dgs/)
"""
        parsed = parse_markdown_papers(sample_md, self.taxonomy)
        self.assertEqual(len(parsed), 2)
        self.assertEqual(parsed[0]["id"], "2403.11831")
        self.assertEqual(parsed[0]["category"], "capture_motion_blur")
        self.assertEqual(parsed[1]["category"], "memory_compression")

    def test_year_then_code_sorting_and_multi_view_render(self) -> None:
        p_2026_nocode = {"short_name": "A", "year": 2026, "code_url": "", "stars": 0, "venue_tier": 1}
        p_2026_code = {"short_name": "B", "year": 2026, "code_url": "https://github.com/a/b", "stars": 10, "venue_tier": 0}
        p_2024_code = {"short_name": "C", "year": 2024, "code_url": "https://github.com/c/d", "stars": 999, "venue_tier": 1}
        ordered = sorted([p_2024_code, p_2026_nocode, p_2026_code], key=sort_key_year_then_code)
        self.assertEqual([p["short_name"] for p in ordered], ["B", "A", "C"])

        content = render_readme()
        self.assertIn("## Latest Highlights (2025–2026)", content)
        self.assertIn("<details>", content)
        self.assertTrue(BY_YEAR_PATH.exists())
        self.assertTrue(DOCS_JSON_PATH.exists())
        data = json.loads(DOCS_JSON_PATH.read_text(encoding="utf-8"))
        self.assertGreater(len(data["papers"]), 100)


if __name__ == "__main__":
    unittest.main()
