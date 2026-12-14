# Inclusion, Scoring & Curation Criteria

This repository is curated automatically every **fortnight (1st and 15th of each month)** using a **100% free, deterministic rule-based pipeline** with human-in-the-loop Pull Request approval.

## 1. Scope (Dual-Track Inclusion)

Every candidate must pass at least one track and avoid the hard noise filter:

- **Track A — Robotics Applications:** Applies 3DGS or 4DGS to robotic perception, SLAM, localization, navigation, active exploration, manipulation, grasping, real-to-sim-to-real digital twins, physics simulation, VLA policies, or embodied world models.
- **Track B — Core 3DGS/4DGS & Capture Advances:** Advances 3DGS/4DGS fundamentals or capture/system constraints relevant to real-world deployment: camera motion blur, rolling shutter, event cameras, fisheye/wide-angle optics, LiDAR/RGB-D/IMU fusion, pose-free/SfM-free/feed-forward initialization, sparse-view/few-shot reconstruction, geometric/surface accuracy (2DGS, SDF, collision meshes), memory/compression/pruning, large-scale scenes, and real-time/edge deployment.
- **Hard Noise Exclusions:** Purely artistic or non-robotics graphics papers (human head/face/hair avatars, portrait relighting, virtual try-on, stylized text-to-3D generation, fashion) are rejected unless they explicitly address a Track A or Track B constraint.

## 2. Deterministic Signal Score (0–100 Points)

| Signal Component | Max Points | Rule-Based Logic (Free APIs) |
| :--- | :---: | :--- |
| **Venue Authority** | 35 | +35 for Tier-1 venues (`ICRA`, `IROS`, `RSS`, `CoRL`, `CVPR`, `ICCV`, `ECCV`, `NeurIPS`, `ICML`, `SIGGRAPH`, `T-RO`, `RA-L`, `IJRR`, `TPAMI`, `ICLR`, `AAAI`); +15 for other peer-reviewed journals/workshops |
| **Code & Buildability** | 25 | +15 for a verified public GitHub/GitLab repo; +10 if the repo has ≥ 25 stars or recent commits (≤ 180 days) |
| **Relevance Density** | 20 | +10 for title match on Track A/B core terms; +10 for robotics/hardware/capture validation cues in abstract (real robot, ROS, FPS/VRAM benchmarks, physical sim, sensor datasets) |
| **Early Momentum** | 20 | +10 for ≥ 10 citations (or ≥ 3 citations within 90 days via OpenAlex); +10 if featured on Hugging Face Daily Papers |

## 3. Code-First Tiering & Preprint Watchlist Policy

- **Core List (`score >= 55` OR `Tier-1 Venue + Verified Code`):** Placed directly in its primary taxonomy section. Within every section, entries with verified `[Code]` are sorted **first** so you can immediately spot buildable baselines.
- **Preprint Watchlist (`35 <= score < 55`):** Placed in the dedicated **Preprint Watchlist** section at the bottom of `README.md` (sorted with code-available preprints first).
- **Auto-Upgrade:** On every fortnightly run, the monitor re-checks Watchlist entries against OpenAlex and GitHub Search. If a Watchlist paper releases public code or gets accepted to a peer-reviewed venue, it is automatically promoted to the **Core List** in the next PR.
- **Auto-Prune:** Unaccepted, code-less preprints that remain on the Watchlist for more than **270 days (~9 months)** are automatically marked `archived: true` so the repo stays fresh.
- **Rejected (`score < 35`):** Logged in `data/rejected_log.json` for auditability without cluttering your fortnightly PR.
