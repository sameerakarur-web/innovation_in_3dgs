"""Unit and integration tests for scoring, migration parsing, Watchlist lifecycle, and README rendering."""

from __future__ import annotations

import datetime as dt
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from migrate_from_zstsandy import parse_markdown_papers  # noqa: E402
from render_readme import render_readme, sort_key_code_first  # noqa: E402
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
        # Accepted at venue -> promote
        accepted = {"tier": "watchlist", "venue": "IROS 2026", "venue_tier": 1, "code_url": "", "added_date": "2026-06-01"}
        self.assertEqual(evaluate_watchlist_lifecycle(accepted, today=today), "promote")

        # Stale (>270d), no code, no venue -> archive
        stale = {"tier": "watchlist", "venue": "arXiv 2025", "venue_tier": 0, "code_url": "", "added_date": "2025-11-01"}
        self.assertEqual(evaluate_watchlist_lifecycle(stale, today=today), "archive")

        # Recent (<270d) -> keep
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
        self.assertEqual(parsed[0]["venue_tier"], 1)
        self.assertEqual(parsed[1]["id"], "2311.13681")
        self.assertEqual(parsed[1]["category"], "memory_compression")
        self.assertTrue(parsed[1]["code_url"].endswith("Compact-3DGS"))

    def test_code_first_sorting_and_readme_render(self) -> None:
        with_code = {"short_name": "A", "year": 2024, "code_url": "https://github.com/a/b", "stars": 10, "venue_tier": 0}
        no_code = {"short_name": "B", "year": 2026, "code_url": "", "stars": 0, "venue_tier": 1}
        ordered = sorted([no_code, with_code], key=sort_key_code_first)
        self.assertEqual(ordered[0]["short_name"], "A")

        content = render_readme()
        self.assertIn("# Awesome 3D & 4D Gaussian Splatting in Robotics", content)
        self.assertIn("## Preprint Watchlist", content)


if __name__ == "__main__":
    unittest.main()
