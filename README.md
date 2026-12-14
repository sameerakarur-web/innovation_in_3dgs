# Awesome 3D & 4D Gaussian Splatting in Robotics

![Total Papers](https://img.shields.io/badge/Papers-208-blue) ![Core](https://img.shields.io/badge/Core-185-brightgreen) ![Public Code](https://img.shields.io/badge/With_Code-125-orange) ![Watchlist](https://img.shields.io/badge/Watchlist-23-yellow) ![Last Updated](https://img.shields.io/badge/Updated-2026--12--14-lightgrey)

A living, fortnightly-monitored collection of **3D & 4D Gaussian Splatting** research for **robotics** and **real-world capture/system advances** (motion blur, rolling shutter, event/fisheye cameras, pose-free initialization, surface geometry, memory efficiency, and real-time deployment).

> **Attribution:** Originally seeded from [zstsandy/Awesome-3D-Gaussian-Splatting-in-Robotics](https://github.com/zstsandy/Awesome-3D-Gaussian-Splatting-in-Robotics) (Zhu et al., *arXiv:2410.12262*) and expanded with an automated, 100% free rule-based monitoring pipeline. See [`CRITERIA.md`](CRITERIA.md) for the scoring rubric and [`CONTRIBUTING.md`](CONTRIBUTING.md) for local setup.

**Legend:** 🛠️ Verified Public Code (sorted first in every section) · 📄 Paper / Preprint only

## Table of Contents

- [Application of 3DGS / 4DGS in Robotics](#application-of-3dgs-4dgs-in-robotics)
  - [Static Scene Reconstruction](#static-scene-reconstruction) (14)
  - [Dynamic Reconstruction & 4DGS](#dynamic-reconstruction-4dgs) (30)
  - [Visual & 4DGS SLAM](#visual-4dgs-slam) (23)
  - [Semantic & Open-Vocabulary SLAM](#semantic-open-vocabulary-slam) (5)
  - [Multi-Sensor Fusion SLAM](#multi-sensor-fusion-slam) (5)
  - [Scene Segmentation, Editing & Scene Graphs](#scene-segmentation-editing-scene-graphs) (40)
  - [Robotic Manipulation & Grasping](#robotic-manipulation-grasping) (5)
  - [Navigation, Planning & Active Exploration](#navigation-planning-active-exploration) (16)
  - [Real-to-Sim-to-Real, Physics & Digital Twins](#real-to-sim-to-real-physics-digital-twins) (2)
  - [VLA, Embodied Policies & World Models](#vla-embodied-policies-world-models) (1)
- [Core Advances & Capture Conditions (3DGS / 4DGS)](#core-advances-capture-conditions-3dgs-4dgs)
  - [Motion Blur, Rolling Shutter & Low-Light Capture](#motion-blur-rolling-shutter-low-light-capture) (7)
  - [Event Cameras, Fisheye & Specialized Optics](#event-cameras-fisheye-specialized-optics) (0)
  - [Pose-Free, SfM-Free & Feed-Forward 3DGS](#pose-free-sfm-free-feed-forward-3dgs) (1)
  - [Sparse-View & Few-Shot 3DGS](#sparse-view-few-shot-3dgs) (7)
  - [Geometric & Surface Accuracy](#geometric-surface-accuracy) (0)
  - [Memory Efficiency & Compression](#memory-efficiency-compression) (18)
  - [Large-Scale, Real-Time & Edge Deployment](#large-scale-real-time-edge-deployment) (9)
- [Ecosystem: Tooling, Simulators & Benchmarks](#ecosystem-tooling-simulators-benchmarks)
  - [Libraries, ROS Packages, Benchmarks & Surveys](#libraries-ros-packages-benchmarks-surveys) (2)
- [Preprint Watchlist](#preprint-watchlist) (23)

## Application of 3DGS / 4DGS in Robotics

*End-to-end robotic perception, mapping, interaction, simulation, and embodied policy learning powered by Gaussian Splatting.*

### Static Scene Reconstruction

*Dense photometric and geometric 3DGS reconstruction of static robotic environments.*

- 🛠️ **GaussianPro**: "GaussianPro: 3D Gaussian Splatting with Progressive Propagation", **ICML 2024**. [[Paper]](https://arxiv.org/abs/2402.14650.pdf) **[[Code]](https://github.com/kcheng1021/GaussianPro)** [[Project]](https://kcheng1021.github.io/gaussianpro.github.io/)
- 🛠️ **Wild-GS**: "Wild-GS: Real-Time Novel View Synthesis from Unconstrained Photo Collections", **NeurIPS 2024**. [[Paper]](https://arxiv.org/abs/2406.10373.pdf) **[[Code]](https://github.com/XuJiacong/Wild-GS)**
- 🛠️ **WildGaussians**: "WildGaussians: 3D Gaussian Splatting in the Wild", **NeurIPS 2024**. [[Paper]](https://arxiv.org/abs/2407.08447.pdf) **[[Code]](https://github.com/jkulhanek/wild-gaussians/)** [[Project]](https://wild-gaussians.github.io//)
- 🛠️ **360-GS**: "360-GS: Layout-guided Panoramic Gaussian Splatting For Indoor Roaming", **arXiv**. [[Paper]](https://arxiv.org/abs/2402.00763.pdf) **[[Code]](https://github.com/LeoDarcy/360GS)**
- 🛠️ **GaussianRoom**: "GaussianRoom: Improving 3D Gaussian Splatting with SDF Guidance and Monocular Cues for Indoor Scene Reconstruction", **arXiv**. [[Paper]](https://arxiv.org/abs/2405.19671.pdf) **[[Code]](https://github.com/xhd0612/GaussianRoom)** `Surface-Mesh`
- 🛠️ **GauStudio**: "GauStudio: A Modular Framework for 3D Gaussian Splatting and Beyond", **arXiv**. [[Paper]](https://arxiv.org/abs/2403.19632.pdf) **[[Code]](https://github.com/GAP-LAB-CUHK-SZ/gaustudio)**
- 🛠️ **PGSR**: "PGSR: Planar-based Gaussian Splatting for Efficient and High-Fidelity Surface Reconstruction", **TVCG 2024**. [[Paper]](https://arxiv.org/abs/2406.06521.pdf) **[[Code]](https://github.com/zju3dv/PGSR)**
- 📄 **HGS-Mapping**: "HGS-Mapping: Online Dense Mapping Using Hybrid Gaussian Representation in Urban Scenes", **RAL 2024**. [[Paper]](https://arxiv.org/abs/2403.20159.pdf)
- 📄 **HO-Gaussian**: "HO-Gaussian: Hybrid Optimization of 3D Gaussian Splatting for Urban Scenes", **ECCV 2024**. [[Paper]](https://arxiv.org/abs/2403.20032.pdf)
- 📄 **SWAG**: "SWAG: Splatting in the Wild images with Appearance-conditioned Gaussians", **ECCV 2024**. [[Paper]](https://arxiv.org/abs/2403.10427.pdf)
- 📄 **TCLC-GS**: "TCLC-GS: Tightly Coupled LiDAR-Camera Gaussian Splatting for Autonomous Driving", **ECCV 2024**. [[Paper]](https://arxiv.org/abs/2404.02410.pdf) `LiDAR`
- 📄 **ActiveSplat**: "ActiveSplat: High-Fidelity Scene Reconstruction through Active Gaussian Splatting", *arXiv*. [[Paper]](https://li-yuetao.github.io/ActiveSplat/ActiveSplat.pdf) [[Project]](https://li-yuetao.github.io/ActiveSplat/)
- 📄 **DHGS**: "DHGS: Decoupled Hybrid Gaussian Splatting for Driving Scene", **arXiv**. [[Paper]](https://arxiv.org/abs/2407.16600.pdf) [[Project]](https://ironbrotherstyle.github.io/dhgs_web///)
- 📄 **IM3DG**: "Integrating Meshes and 3D Gaussians for Indoor Scene Reconstruction with SAM Mask Guidance", **arXiv**. [[Paper]](https://arxiv.org/abs/2407.16173.pdf) `Surface-Mesh`

### Dynamic Reconstruction & 4DGS

*Time-varying 4D Gaussian Splatting and dynamic scene modeling for non-static environments.*

- 🛠️ **EgoGaussian**: "EgoGaussian: Dynamic Scene Understanding from Egocentric Video with 3D Gaussian Splatting", *3DV 2025*. [[Paper]](https://arxiv.org/pdf/2406.19811) **[[Code]](https://github.com/zdwww/EgoGaussian)** [[Project]](https://zdwww.github.io/egogs.github.io/)
- 🛠️ **Dynamic 3DG**: "Dynamic 3D Gaussians: Tracking by Persistent Dynamic View Synthesis", *3DV 2024*. [[Paper]](https://arxiv.org/pdf/2308.09713) **[[Code]](https://github.com/JonathonLuiten/Dynamic3DGaussians)** [[Project]](https://dynamic3dgaussians.github.io/)
- 🛠️ **3DGStream**: "3DGStream: On-the-Fly Training of 3D Gaussians for Efficient Streaming of Photo-Realistic Free-Viewpoint Videos", *CVPR 2024*. [[Paper]](https://arxiv.org/pdf/2403.01444) **[[Code]](https://github.com/SJoJoK/3DGStream)** [[Project]](https://sjojok.github.io/3dgstream)
- 🛠️ **4D-Rotor**: "4D-Rotor Gaussian Splatting: Towards Efficient Novel View Synthesis for Dynamic Scenes", *SIGGRAPH 2024*. [[Paper]](https://arxiv.org/pdf/2402.03307) **[[Code]](https://github.com/weify627/4D-Rotor-Gaussians)** [[Project]](https://weify627.github.io/4drotorgs/)
- 🛠️ **4DGaussians**: "4D Gaussian Splatting for Real-Time Dynamic Scene Rendering", *CVPR 2024*. [[Paper]](https://arxiv.org/pdf/2310.08528) **[[Code]](https://github.com/hustvl/4DGaussians)** [[Project]](https://guanjunwu.github.io/4dgs/) `4DGS`
- 🛠️ **4DGF**: "Dynamic 3D Gaussian Fields for Urban Areas", **ECCV 2024**. [[Paper]](https://arxiv.org/pdf/2406.03175) **[[Code]](https://github.com/tobiasfshr/map4d)** [[Project]](https://tobiasfshr.github.io/pub/4dgf/)
- 🛠️ **Deformable 3DG**: "Deformable 3D Gaussians for High-Fidelity Monocular Dynamic Scene Reconstruction", *CVPR 2024*. [[Paper]](https://arxiv.org/pdf/2309.13101) **[[Code]](https://github.com/ingra14m/Deformable-3D-Gaussians)** [[Project]](https://ingra14m.github.io/Deformable-Gaussians/) `Deformable`
- 🛠️ **DGM**: "Dynamic Gaussian Marbles for Novel View Synthesis of Casual Monocular Videos", *SIGGRAPH Asia 2024*. [[Paper]](https://arxiv.org/pdf/2406.18717) **[[Code]](https://github.com/coltonstearns/dynamic-gaussian-marbles)** [[Project]](https://geometry.stanford.edu/projects/dynamic-gaussian-marbles.github.io/) `4DGS`
- 🛠️ **DrivingGaussian**: "DrivingGaussian: Composite Gaussian Splatting for Surrounding Dynamic Autonomous Driving Scenes", **CVPR 2024**. [[Paper]](https://arxiv.org/pdf/2312.07920) **[[Code]](https://github.com/VDIGPKU/DrivingGaussian)** [[Project]](https://pkuvdig.github.io/DrivingGaussian/)
- 🛠️ **ED3DGS**: "Per-Gaussian Embedding-Based Deformation for Deformable 3D Gaussian Splatting", *ECCV 2024*. [[Paper]](https://arxiv.org/pdf/2404.03613) **[[Code]](https://github.com/JeongminB/E-D3DGS)** [[Project]](https://jeongminb.github.io/e-d3dgs/) `Deformable`
- 🛠️ **Gaussian-Flow**: "Gaussian-Flow: 4D Reconstruction with Dynamic 3D Gaussian Particle", *CVPR 2024*. [[Paper]](https://arxiv.org/pdf/2312.03431) **[[Code]](https://github.com/NJU-3DV/Gaussian-Flow)** [[Project]](https://nju-3dv.github.io/projects/Gaussian-Flow)
- 🛠️ **HUGS**: "HUGS: Holistic Urban 3D Scene Understanding via Gaussian Splatting", **CVPR 2024**. [[Paper]](https://arxiv.org/pdf/2403.12722) **[[Code]](https://github.com/hyzhou404/HUGS)** [[Project]](https://xdimlab.github.io/hugs_website)
- 🛠️ **P4DGS**: "Real-time Photorealistic Dynamic Scene Representation and Rendering with 4D Gaussian Splatting", *ICLR 2024*. [[Paper]](https://arxiv.org/pdf/2310.10642) **[[Code]](https://github.com/fudan-zvg/4d-gaussian-splatting)** [[Project]](https://fudan-zvg.github.io/4d-gaussian-splatting/) `4DGS`
- 🛠️ **SC-GS**: "SC-GS: Sparse-Controlled Gaussian Splatting for Editable Dynamic Scenes", **CVPR 2024**. [[Paper]](https://arxiv.org/pdf/2312.14937) **[[Code]](https://github.com/yihua7/SC-GS)**
- 🛠️ **SP-GS**: "Superpoint Gaussian Splatting for Real-Time High-Fidelity Dynamic Scene Reconstruction", *ICML 2024*. [[Paper]](https://arxiv.org/pdf/2406.03697) **[[Code]](https://github.com/dnvtmf/SP_GS)** [[Project]](https://dnvtmf.github.io/SP_GS.github.io)
- 🛠️ **STG**: "Spacetime Gaussian Feature Splatting for Real-Time Dynamic View Synthesis", **CVPR 2024**. [[Paper]](https://arxiv.org/pdf/2312.16812) **[[Code]](https://github.com/oppo-us-research/SpacetimeGaussians)** [[Project]](https://oppo-us-research.github.io/SpacetimeGaussians-website/)
- 🛠️ **Street Gaussians**: "Street Gaussians: Modeling Dynamic Urban Scenes with Gaussian Splatting", **ECCV 2024**. [[Paper]](https://arxiv.org/pdf/2401.01339) **[[Code]](https://github.com/zju3dv/street_gaussians)** [[Project]](https://zju3dv.github.io/street_gaussians/)
- 🛠️ **MoSca**: "MoSca: Dynamic Gaussian Fusion from Casual Videos via 4D Motion Scaffolds", **arXiv**. [[Paper]](https://arxiv.org/pdf/2405.17421) **[[Code]](https://github.com/JiahuiLei/MoSca)** [[Project]](https://www.cis.upenn.edu/~leijh/projects/mosca) `4DGS`
- 🛠️ **S^3Gaussian**: "S^3Gaussian: Self-Supervised Street Gaussians for Autonomous Driving", **arXiv**. [[Paper]](https://arxiv.org/pdf/2405.20323) **[[Code]](https://github.com/nnanhuang/S3Gaussian/)** [[Project]](https://wzzheng.net/S3Gaussian/)
- 🛠️ **Efficient 3DG**: "An Efficient 3D Gaussian Representation for Monocular/Multi-view Dynamic Scenes", *arXiv*. [[Paper]](https://arxiv.org/pdf/2311.12897v1) **[[Code]](https://github.com/raven38/EfficientDynamic3DGaussian)**
- 🛠️ **PVG**: "Periodic Vibration Gaussian: Dynamic Urban Scene Reconstruction and Real-time Rendering", **arXiv**. [[Paper]](https://arxiv.org/pdf/2311.18561) **[[Code]](https://github.com/fudan-zvg/PVG)** [[Project]](https://fudan-zvg.github.io/PVG/)
- 📄 **AmbientGaussian**: "Modeling Ambient Scene Dynamics for Free-view Synthesis", *SIGGRAPH 2024*. [[Paper]](https://arxiv.org/pdf/2406.09395) [[Project]](https://ambientgaussian.github.io/)
- 📄 **GaGS**: "3D Geometry-Aware Deformable Gaussian Splatting for Dynamic View Synthesis", **CVPR 2024**. [[Paper]](https://arxiv.org/pdf/2404.06270) [[Project]](https://npucvr.github.io/GaGS/) `Deformable`
- 📄 **AutoSplat**: "AutoSplat: Constrained Gaussian Splatting for Autonomous Driving Scene Reconstruction", *arXiv*. [[Paper]](https://arxiv.org/pdf/2407.02598) [[Project]](https://autosplat.github.io/)
- 📄 **GS-LK**: "Gaussian Splatting LK", **arXiv**. [[Paper]](https://arxiv.org/pdf/2407.11309)
- 📄 **R3DG**: "A Refined 3D Gaussian Representation for High-Quality Dynamic Scene Reconstruction", **arXiv**. [[Paper]](https://arxiv.org/pdf/2405.17891)
- 📄 **S4D**: "S4D: Streaming 4D Real-World Reconstruction with Gaussians and 3D Control Points", **arXiv**. [[Paper]](https://arxiv.org/pdf/2408.13036)
- 📄 **VDG**: "VDG: Vision-Only Dynamic Gaussian for Driving Simulation", **arXiv**. [[Paper]](https://arxiv.org/pdf/2406.18198) [[Project]](https://3d-aigc.github.io/VDG) `4DGS`
- 📄 **GauFRe**: "GauFRe: Gaussian Deformation Fields for Real-time Dynamic Novel View Synthesis", **arXiv**. [[Paper]](https://arxiv.org/pdf/2312.11458) [[Project]](https://lynl7130.github.io/gaufre/index.html)
- 📄 **SWAGS**: "SWAGS: Sampling Windows Adaptively for Dynamic 3D Gaussian Splatting", **arXiv**. [[Paper]](https://arxiv.org/pdf/2312.13308v1)

### Visual & 4DGS SLAM

*Monocular, stereo, RGB-D, and dynamic 4D Gaussian Splatting SLAM.*

- 🛠️ **LoopSplat**: "LoopSplat: Loop Closure by Registering 3D Gaussian Splats", *3DV 2025*. [[Paper]](https://arxiv.org/abs/2408.10154) **[[Code]](https://github.com/GradientSpaces/LoopSplat)** [[Project]](https://loopsplat.github.io/)
- 🛠️ **CG-SLAM**: "CG-SLAM: Efficient Dense RGB-D SLAM in a Consistent Uncertainty-aware 3D Gaussian Field", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2403.16095) **[[Code]](https://github.com/hjr37/CG-SLAM)** [[Project]](https://zju3dv.github.io/cg-slam/)
- 🛠️ **GS-ICP SLAM**: "RGBD GS-ICP SLAM", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2403.12550) **[[Code]](https://github.com/Lab-of-AI-and-Robotics/GS_ICP_SLAM)**
- 🛠️ **GSFusion**: "GSFusion: Online RGB-D Mapping Where Gaussian Splatting Meets TSDF Fusion", *RAL 2024*. [[Paper]](https://arxiv.org/abs/2408.12677) **[[Code]](https://github.com/smartroboticslab/GSFusion)** [[Project]](https://gs-fusion.github.io/) `Surface-Mesh`
- 🛠️ **IG-SLAM**: "IG-SLAM: Instant Gaussian SLAM", *ECCV 2024 NeuSLAM Workshop*. [[Paper]](https://arxiv.org/abs/2408.01126) **[[Code]](https://github.com/Liouvi/IG-SLAM)**
- 🛠️ **MGS-SLAM**: "MGS-SLAM: Monocular Sparse Tracking and Gaussian Mapping with Depth Smooth Regularization", *RAL 2024*. [[Paper]](https://arxiv.org/abs/2405.06241) **[[Code]](https://github.com/Z-Pengcheng/MGS-SLAM)**
- 🛠️ **MonoGS**: "Gaussian splatting slam", *CVPR 2024*. [[Paper]](https://arxiv.org/abs/2312.06741) **[[Code]](https://github.com/muskie82/MonoGS)** [[Project]](https://rmurai.co.uk/projects/GaussianSplattingSLAM/)
- 🛠️ **Photo-SLAM**: "Photo-SLAM: Real-time Simultaneous Localization and Photorealistic Mapping for Monocular, Stereo, and RGB-D Cameras", *CVPR 2024*. [[Paper]](https://arxiv.org/abs/2311.16728) **[[Code]](https://github.com/HuajianUP/Photo-SLAM)** [[Project]](https://huajianup.github.io/research/Photo-SLAM/)
- 🛠️ **RTG-SLAM**: "RTG-SLAM: Real-time 3D Reconstruction at Scale using Gaussian Splatting", *SIGGRAPH 2024*. [[Paper]](https://arxiv.org/abs/2404.19706) **[[Code]](https://github.com/MisEty/RTG-SLAM)** [[Project]](https://gapszju.github.io/RTG-SLAM/)
- 🛠️ **SplaTAM**: "SplaTAM: Splat, Track & Map 3D Gaussians for Dense RGB-D SLAM", *CVPR 2024*. [[Paper]](https://arxiv.org/abs/2312.02126) **[[Code]](https://github.com/spla-tam/SplaTAM)** [[Project]](https://spla-tam.github.io/)
- 🛠️ **Splat-SLAM**: "Splat-SLAM: Globally Optimized RGB-only SLAM with 3D Gaussians", *arxiv*. [[Paper]](https://arxiv.org/abs/2405.16544) **[[Code]](https://github.com/google-research/Splat-SLAM)**
- 🛠️ **TAMBRIDGE**: "TAMBRIDGE: Bridging Frame-Centered Tracking and 3D Gaussian Splatting for Enhanced SLAM", *arxiv*. [[Paper]](https://arxiv.org/abs/2405.19614) **[[Code]](https://github.com/ZeldaFromHeaven/TAMBRIDGE-DAVID)** [[Project]](https://zeldafromheaven.github.io/TAMBRIDGE/)
- 🛠️ **Gaussian-SLAM**: "Gaussian-SLAM: Photo-realistic Dense SLAM with Gaussian Splatting", *arxiv*. [[Paper]](https://arxiv.org/abs/2312.10070) **[[Code]](https://github.com/VladimirYugay/Gaussian-SLAM)** [[Project]](https://vladimiryugay.github.io/gaussian_slam/)
- 📄 **4DGS-SLAM**: "4D Gaussian Splatting SLAM", *ICCV 2025*. [[Paper]](https://arxiv.org/abs/2503.16710) [[Project]](https://liyan.me/project/gs/4dgsslam.html) `4DGS`
  - Incremental RGB-D camera tracking and 4D Gaussian radiance fields separating static and dynamic primitives with optical flow.
- 📄 **GS-SLAM**: "GS-SLAM: Dense Visual SLAM with 3D Gaussian Splatting", *CVPR 2024*. [[Paper]](https://arxiv.org/abs/2311.11700) [[Project]](https://gs-slam.github.io/)
- 📄 **HF-SLAM**: "High-Fidelity SLAM Using Gaussian Splatting with Rendering-Guided Densification and Regularized Optimization", *IROS 2024*. [[Paper]](https://arxiv.org/abs/2403.12535)
- 📄 **I^2-SLAM**: "I^2-SLAM: Inverting Imaging Process for Robust Photorealistic Dense SLAM", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2407.11347)
- 📄 **Compact-SLAM**: "Compact 3D Gaussian Splatting For Dense Visual SLAM", *arxiv*. [[Paper]](https://arxiv.org/abs/2403.11247) `Compression`
- 📄 **MG-SLAM**: "Structure Gaussian SLAM with Manhattan World Hypothesis", *arxiv*. [[Paper]](https://arxiv.org/abs/2405.20031)
- 📄 **MonoG-SLAM**: "Monocular Gaussian SLAM with Language Extended Loop Closure", *arxiv*. [[Paper]](https://arxiv.org/abs/2405.13748)
- 📄 **MotionGS**: "MotionGS: Compact Gaussian Splatting SLAM by Motion Filter", *arxiv*. [[Paper]](https://arxiv.org/abs/2405.11129) `Compression`
- 📄 **NGM-SLAM**: "NGM-SLAM: Gaussian Splatting SLAM with Radiance Field Submap", *arxiv*. [[Paper]](https://arxiv.org/abs/2405.05702)
- 📄 **Visual SLAM with 3D Gaussian Pri**: "Visual SLAM with 3D Gaussian Primitives and Depth Priors Enabling Novel View Synthesis", *arxiv*. [[Paper]](https://arxiv.org/abs/2408.05635)

### Semantic & Open-Vocabulary SLAM

*Dense SLAM embedding language, semantic, or instance features directly into 3D Gaussians.*

- 🛠️ **LEGS**: "Language-Embedded Gaussian Splats (LEGS): Incrementally Building Room-Scale Representations with a Mobile Robot", *IROS 2024*. [[Paper]](https://arxiv.org/abs/2409.18108) **[[Code]](https://github.com/BerkeleyAutomation/L3GS)** [[Project]](https://berkeleyautomation.github.io/LEGS/)
- 🛠️ **SGS-SLAM**: "SGS-SLAM: Semantic Gaussian Splatting For Neural Dense SLAM", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2402.03246) **[[Code]](https://github.com/ShuhongLL/SGS-SLAM)**
- 🛠️ **GS3LAM**: "GS3LAM: Gaussian Semantic Splatting SLAM", *ACM MM 2024*. [[Paper]](https://dl.acm.org/doi/10.1145/3664647.3680739) **[[Code]](https://github.com/lif314/GS3LAM)**
- 🛠️ **SemGauss-SLAM**: "SemGauss-SLAM: Dense Semantic Gaussian Splatting SLAM", *arxiv*. [[Paper]](https://arxiv.org/abs/2403.07494) **[[Code]](https://github.com/IRMVLab/SemGauss-SLAM)**
- 📄 **NEDS-SLAM**: "NEDS-SLAM: A Neural Explicit Dense Semantic SLAM Framework using 3D Gaussian Splatting", *RAL 2024*. [[Paper]](https://arxiv.org/abs/2403.11679)

### Multi-Sensor Fusion SLAM

*LiDAR, IMU, radar, or event-camera fused Gaussian Splatting SLAM and odometry.*

- 🛠️ **PLS-GS**: "PLS-GS: Probabilistic Lidar Scaffolds for Compact, Surface-Aligned Gaussian Splatting", *Accepted to WACV 2027. Main paper and supplement*. [[Paper]](https://arxiv.org/abs/2611.10699) **[[Code ★2]](https://github.com/k-harikumar/PLS-GS)** `LiDAR` `Compression`
  - We introduce PLS-GS, a probabilistic LiDAR scaffold for Gaussian Splatting that exploits this complementary sensing setting to construct a compact 3DGS…
- 🛠️ **LIV-GaussMap**: "LIV-GaussMap: LiDAR-Inertial-Visual Fusion for Real-time 3D Radiance Field Map Rendering", *RAL 2024*. [[Paper]](https://arxiv.org/abs/2401.14857) **[[Code]](https://github.com/sheng00125/LIV-GaussMap)** `LiDAR`
- 🛠️ **MM3DGS-SLAM**: "MM3DGS-SLAM: Multi-modal 3D Gaussian Splatting for SLAM Using Vision, Depth, and Inertial Measurements", *IROS 2024*. [[Paper]](https://arxiv.org/pdf/2404.00923) **[[Code]](https://github.com/VITA-Group/MM3DGS-SLAM)** [[Project]](https://vita-group.github.io/MM3DGS-SLAM/)
- 🛠️ **Gaussian-LIC**: "Gaussian-LIC: Real-Time Photo-Realistic SLAM with Gaussian Splatting and LiDAR-Inertial-Camera Fusion", *arxiv*. [[Paper]](https://arxiv.org/abs/2404.06926) **[[Code]](https://github.com/APRIL-ZJU/Gaussian-LIC)** `LiDAR`
- 📄 **MM-Gaussian**: "MM-Gaussian: 3D Gaussian-based Multi-modal Fusion for Localization and Reconstruction in Unbounded Scenes", *arxiv*. [[Paper]](https://arxiv.org/abs/2404.04026)

### Scene Segmentation, Editing & Scene Graphs

*3D instance/semantic segmentation, language fields, scene editing, and Gaussian scene graphs.*

- 🛠️ **DGE**: "DGE: Direct Gaussian 3D Editing by Consistent Multi-view Editing", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2404.18929) **[[Code]](https://github.com/silent-chen/DGE)** [[Project]](https://silent-chen.github.io/DGE/)
- 🛠️ **EgoLifter**: "EgoLifter: Open-world 3D Segmentation for Egocentric Perception", *ECCV 2024*. [[Paper]](https://arxiv.org/pdf/2403.18118) **[[Code]](https://github.com/facebookresearch/egolifter)** [[Project]](https://egolifter.github.io/)
- 🛠️ **Feature 3DGS**: "Feature 3DGS: Supercharging 3D Gaussian Splatting to Enable Distilled Feature Fields", *CVPR 2024*. [[Paper]](https://arxiv.org/pdf/2312.03203) **[[Code]](https://github.com/ShijieZhou-UCLA/feature-3dgs)** [[Project]](https://feature-3dgs.github.io/)
- 🛠️ **Feature Splatting**: "Feature Splatting: Language-Driven Physics-Based Scene Synthesis and Editing", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2404.01223) **[[Code]](https://github.com/vuer-ai/feature-splatting-inria)** [[Project]](https://feature-splatting.github.io/)
- 🛠️ **GaussCtrl**: "GaussCtrl: Multi-View Consistent Text-Driven 3D Gaussian Splatting Editing", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2403.08733) **[[Code]](https://github.com/ActiveVisionLab/gaussctrl)** [[Project]](https://gaussctrl.active.vision/)
- 🛠️ **Gaussian Grouping**: "Gaussian Grouping: Segment and Edit Anything in 3D Scenes", **ECCV 2024**. [[Paper]](https://arxiv.org/pdf/2312.00732) **[[Code]](https://github.com/lkeab/gaussian-grouping)**
- 🛠️ **GaussianEditor**: "GaussianEditor: Swift and Controllable 3D Editing with Gaussian Splatting", *CVPR 2024*. [[Paper]](https://arxiv.org/abs/2311.14521) **[[Code]](https://github.com/buaacyw/GaussianEditor)** [[Project]](https://buaacyw.github.io/gaussian-editor/)
- 🛠️ **GScream**: "GScream: Learning 3D Geometry and Feature Consistent Gaussian Splatting for Object Removal", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2404.13679) **[[Code]](https://github.com/W-Ted/GScream)**
- 🛠️ **OpenGaussian**: "OpenGaussian: Towards Point-Level 3D Gaussian-based Open Vocabulary Understanding", *NeurIPS 2024*. [[Paper]](https://arxiv.org/pdf/2406.02058) **[[Code]](https://github.com/yanmin-wu/OpenGaussian)** [[Project]](https://3d-aigc.github.io/OpenGaussian)
- 🛠️ **StyleGaussian**: "StyleGaussian: Instant 3D Style Transfer with Gaussian Splatting", *SIGGRAPH Asia 2024*. [[Paper]](https://arxiv.org/abs/2403.07807) **[[Code]](https://github.com/Kunhao-Liu/StyleGaussian)** [[Project]](https://kunhao-liu.github.io/StyleGaussian/)
- 🛠️ **Texture-GS**: "Texture-GS: Disentangling the Geometry and Texture for 3D Gaussian Splatting Editing", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2403.10050) **[[Code]](https://github.com/slothfulxtx/Texture-GS)**
- 🛠️ **SA4D**: "Segment Any 4D Gaussians", **arXiv**. [[Paper]](https://arxiv.org/pdf/2407.04504) **[[Code]](https://jsxzs.github.io/sa4d/)** `4DGS`
- 🛠️ **Semantic Gaussians**: "Semantic Gaussians: Open-Vocabulary Scene Understanding with 3D Gaussian Splatting", *arXiv*. [[Paper]](https://arxiv.org/pdf/2403.15624) **[[Code]](https://github.com/sharinka0715/semantic-gaussians)** [[Project]](https://sharinka0715.github.io/semantic-gaussians/)
- 🛠️ **StyleSplat**: "StyleSplat: 3D Object Style Transfer with Gaussian Splatting", *arxiv*. [[Paper]](https://arxiv.org/abs/2407.09473) **[[Code]](https://github.com/bernard0047/style-splat)** [[Project]](https://bernard0047.github.io/stylesplat/)
- 🛠️ **TIP-Editor**: "TIP-Editor: An Accurate 3D Editor Following Both Text-Prompts And Image-Prompts", *TOG 2024*. [[Paper]](https://arxiv.org/abs/2401.14828) **[[Code]](https://github.com/zjy526223908/TIP-Editor)** [[Project]](https://zjy526223908.github.io/TIP-Editor/)
- 🛠️ **SAGA**: "Segment Any 3D Gaussians", **arXiv**. [[Paper]](https://arxiv.org/abs/2312.00860) **[[Code]](https://github.com/Jumpat/SegAnyGAussians)**
- 📄 **Localized Gaussian Splatting Edi**: "Localized Gaussian Splatting Editing with Contextual Awareness", **WACV 2025**. [[Paper]](https://arxiv.org/abs/2408.00083)
- 📄 **RT-GS2**: "RT-GS2: Real-Time Generalizable Semantic Segmentation for 3D Gaussian Representations of Radiance Fields", *BMVC 2024*. [[Paper]](https://arxiv.org/pdf/2405.18033) [[Project]](https://mbjurca.github.io/rt-gs2/)
- 📄 **3DEgo**: "3DEgo: 3D Editing on the Go!", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2407.10102) [[Project]](https://3dego.github.io/)
- 📄 **Click-Gaussian**: "Click-Gaussian: Interactive Segmentation to Any 3D Gaussians", *ECCV 2024*. [[Paper]](https://arxiv.org/pdf/2407.11793) [[Project]](https://seokhunchoi.github.io/Click-Gaussian/)
- 📄 **GaussianEditor**: "GaussianEditor: Editing 3D Gaussians Delicately with Text Instructions", **CVPR 2024**. [[Paper]](https://arxiv.org/abs/2311.16037)
- 📄 **ReGS**: "Reference-based Controllable Scene Stylization with Gaussian Splatting", **NeurIPS 2024**. [[Paper]](https://arxiv.org/abs/2407.07220)
- 📄 **View-Consistent 3D Editing with **: "View-Consistent 3D Editing with Gaussian Splatting", **ECCV 2024**. [[Paper]](https://arxiv.org/abs/2403.11868)
- 📄 **3D Gaussian Editing with A Singl**: "3D Gaussian Editing with A Single Image", **ACMMM 2024**. [[Paper]](https://arxiv.org/abs/2408.07540)
- 📄 **CGC**: "Contrastive Gaussian Clustering: Weakly Supervised 3D Scene Segmentation", **arXiv**. [[Paper]](https://arxiv.org/pdf/2404.12784)
- 📄 **CLIP-GS**: "CLIP-GS: CLIP-Informed Gaussian Splatting for Real-time and View-consistent 3D Semantic Understanding", **arXiv**. [[Paper]](https://arxiv.org/pdf/2404.14249) [[Project]](https://gbliao.github.io/CLIP-GS.github.io/)
- 📄 **CoSSegGaussians**: "CoSSegGaussians: Compact and Swift Scene Segmenting 3D Gaussians with Dual Feature Fusion", *arXiv*. [[Paper]](https://arxiv.org/abs/2401.05925v1) [[Project]](https://david-dou.github.io/CoSSegGaussians/) `Compression`
- 📄 **FMGS**: "FMGS: Foundation Model Embedded 3D Gaussian Splatting for Holistic 3D Scene Understanding", *IJCV 2024*. [[Paper]](https://arxiv.org/pdf/2401.01970) [[Project]](https://xingxingzuo.github.io/fmgs)
- 📄 **Gaga**: "Gaga: Group Any Gaussians via 3D-aware Memory Bank", *arXiv*. [[Paper]](https://arxiv.org/abs/2404.07977)
- 📄 **Gaussian Splatting in Style**: "Gaussian Splatting in Style", *arxiv*. [[Paper]](https://arxiv.org/abs/2403.08498)
- 📄 **GaussianBeV**: "GaussianBeV: 3D Gaussian Representation meets Perception Models for BeV Segmentation", **arXiv**. [[Paper]](https://arxiv.org/pdf/2407.14108)
- 📄 **GSEdit**: "GSEdit: Efficient Text-Guided Editing of 3D Objects via Gaussian Splatting", **arXiv**. [[Paper]](https://arxiv.org/abs/2403.05154)
- 📄 **ICE-G**: "ICE-G: Image Conditional Editing of 3D Gaussian Splats", *arxiv*. [[Paper]](https://arxiv.org/abs/2406.08488) [[Project]](https://ice-gaussian.github.io/)
- 📄 **InstantStyleGaussian**: "InstantStyleGaussian: Efficient Art Style Transfer with 3D Gaussian Splatting", *arxiv*. [[Paper]](https://arxiv.org/abs/2408.04249)
- 📄 **SAGD**: "SAGD: Boundary-Enhanced Segment Anything in 3D Gaussian via Gaussian Decomposition", **arXiv**. [[Paper]](https://arxiv.org/pdf/2401.17857)
- 📄 **StylizedGS**: "StylizedGS: Controllable Stylization for 3D Gaussian Splatting", *arxiv*. [[Paper]](https://arxiv.org/abs/2404.05220)
- 📄 **TIGER**: "TIGER: Text-Instructed 3D Gaussian Retrieval and Coherent Editing", *arXiv*. [[Paper]](https://arxiv.org/abs/2405.14455) [[Project]](https://xutanxing.github.io/TIGER/)
- 📄 **TrAME**: "TrAME: Trajectory-Anchored Multi-View Editing for Text-Guided 3D Gaussian Splatting Manipulation", **arXiv**. [[Paper]](https://arxiv.org/abs/2407.02034)
- 📄 **3DG Seg**: "2D-Guided 3D Gaussian Segmentation", **arXiv**. [[Paper]](https://arxiv.org/pdf/2312.16047)
- 📄 **Point'n Move**: "Point'n Move: Interactive Scene Object Manipulation on Gaussian Splatting Radiance Fields", **arXiv**. [[Paper]](https://arxiv.org/abs/2311.16737)

### Robotic Manipulation & Grasping

*Grasp synthesis, dexterous manipulation, object pose tracking, and trajectory generation with 3DGS.*

- 🛠️ **GaussianGrasper**: "GaussianGrasper: 3D Language Gaussian Splatting for Open-vocabulary Robotic Grasping", *RAL 2024*. [[Paper]](https://arxiv.org/abs/2403.09637) **[[Code]](https://github.com/MrSecant/GaussianGrasper)** [[Project]](https://mrsecant.github.io/GaussianGrasper/)
- 🛠️ **ManiGaussian**: "ManiGaussian: Dynamic Gaussian Splatting for Multi-task Robotic Manipulation", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2403.08321) **[[Code]](https://github.com/GuanxingLu/ManiGaussian)** [[Project]](https://guanxinglu.github.io/ManiGaussian/) `4DGS`
- 🛠️ **Splat-MOVER**: "Splat-MOVER: Multi-Stage, Open-Vocabulary Robotic Manipulation via Editable Gaussian Splatting", *CoRL 2024*. [[Paper]](https://arxiv.org/abs/2405.04378) **[[Code]](https://github.com/StanfordMSL/Splat-MOVER)** [[Project]](https://splatmover.github.io/)
- 📄 **GSWAM**: "GSWAM: A Unified Gaussian World Action Model for Robotic Manipulation", *CoRL 2026, Project page: https://xyz1206.github.*. [[Paper]](https://arxiv.org/abs/2612.01342) `Real-Robot`
  - To address this, we propose GSWAM, a world action model based on 3D Gaussian Splatting (3DGS), which jointly models scene dynamics and robot actions in a unified…
- 📄 **Object-Aware Gaussian Splatting **: "Object-Aware Gaussian Splatting for Robotic Manipulation", *ICRA 2024 Workshop*. [[Paper]](https://openreview.net/pdf?id=gdRI43hDgo) [[Project]](https://object-aware-gaussian.github.io/)

### Navigation, Planning & Active Exploration

*Collision-free path planning, localization, active view selection, and autonomous exploration in 3DGS maps.*

- 🛠️ **6DGS**: "6DGS: 6D Pose Estimation from a Single Image and a 3D Gaussian Splatting Model", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2407.15484) **[[Code]](https://github.com/mbortolon97/6dgs)** [[Project]](https://mbortolon97.github.io/6dgs/)
- 🛠️ **CF-3DG**: "COLMAP-Free 3D Gaussian Splatting", *CVPR 2024*. [[Paper]](https://arxiv.org/abs/2312.07504) **[[Code]](https://github.com/NVlabs/CF-3DGS)** [[Project]](https://oasisyang.github.io/colmap-free-3dgs/) `Pose-Free`
- 🛠️ **COGS**: "A Construct-Optimize Approach to Sparse View Synthesis without Camera Pose", *SIGGRAPH 2024*. [[Paper]](https://arxiv.org/abs/2405.03659) **[[Code]](https://github.com/RaymondJiangkw/COGS)** [[Project]](https://raymondjiangkw.github.io/cogs.github.io/)
- 🛠️ **GaussReg**: "GaussReg: Fast 3D Registration with Gaussian Splatting", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2407.05254) **[[Code]](https://github.com/GAP-LAB-CUHK-SZ/GaussReg)** [[Project]](https://jiahao620.github.io/gaussreg/)
- 🛠️ **GGRt**: "GGRt: Towards Pose-free Generalizable 3D Gaussian Splatting in Real-time", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2403.10147) **[[Code]](https://github.com/lifuguan/GGRt_official)** [[Project]](https://3d-aigc.github.io/GGRt/) `Pose-Free`
- 🛠️ **GS-Planner**: "GS-Planner: A Gaussian-Splatting-based Planning Framework for Active High-Fidelity Reconstruction", *IROS 2024*. [[Paper]](https://arxiv.org/abs/2405.10142) **[[Code]](https://github.com/XiaohanLei/GaussNav)** [[Project]](https://xiaohanlei.github.io/projects/GaussNav/)
- 🛠️ **3DGS-ReLoc**: "3DGS-ReLoc: 3D Gaussian Splatting for Map Representation and Visual ReLocalization", *arxiv*. [[Paper]](https://arxiv.org/abs/2403.11367) **[[Code]](https://github.com/avinashpaliwal/CoherentGS)** [[Project]](https://people.engr.tamu.edu/nimak/Papers/CoherentGS/index.html)
- 🛠️ **iComMa**: "iComMa: Inverting 3D Gaussian Splatting for Camera Pose Estimation via Comparing and Matching", *arxiv*. [[Paper]](https://arxiv.org/abs/2312.09031) **[[Code]](https://github.com/YuanSun-XJTU/iComMa)**
- 📄 **Enhancing Visual Relocalization **: "Enhancing Visual Relocalization with Dense Scene Coordinates Derived from 3D Gaussian Splatting", *ICRA 2024 Workshop*. [[Paper]](https://openreview.net/pdf?id=QPJGhB1sLm)
- 📄 **Beyond Uncertainty**: "Beyond Uncertainty: Risk-Aware Active View Acquisition for Safe Robot Navigation and 3D Scene Understanding with FisherRF", *arxiv*. [[Paper]](https://arxiv.org/abs/2403.11396)
- 📄 **GSLoc**: "GSLoc: Efficient Camera Pose Refinement via 3D Gaussian Splatting", *arxiv*. [[Paper]](https://arxiv.org/abs/2408.11085)
- 📄 **HGS-Planner**: "HGS-Planner: Hierarchical Planning Framework for Active Scene Reconstruction Using 3D Gaussian Splatting", *arXiv*. [[Paper]](https://arxiv.org/pdf/2409.17624)
- 📄 **Let’s Make a Splan**: "Let’s Make a Splan: Risk-Aware Trajectory Optimization in a Normalized Gaussian Splat", *arXiv*. [[Paper]](https://arxiv.org/pdf/2409.16915) [[Project]](https://roahmlab.github.io/splanning/)
- 📄 **RT-GuIDE**: "RT-GuIDE: Real-Time Gaussian Splatting for Information-Driven Exploration", *arXiv*. [[Paper]](https://arxiv.org/pdf/2409.18122) [[Project]](https://tyuezhan.github.io/RT_GuIDE/)
- 📄 **SAFER-Splat**: "SAFER-Splat: A Control Barrier Function for Safe Navigation with Online Gaussian Splatting Maps", *arXiv*. [[Paper]](https://arxiv.org/pdf/2409.09868) [[Project]](https://chengine.github.io/safer-splat/)
- 📄 **Splat-Nav**: "Splat-Nav: Safe Real-Time Robot Navigation in Gaussian Splatting Maps", *arxiv*. [[Paper]](https://arxiv.org/abs/2403.02751)

### Real-to-Sim-to-Real, Physics & Digital Twins

*Interactive digital twins, collision-ready geometry, soft-body/deformable dynamics, and closed-loop simulators.*

- 🛠️ **Real2Sim-SoftBody-GS**: "Real-to-Sim Robot Policy Evaluation with Gaussian Splatting Simulation of Soft-Body Interactions", *ICRA 2026*. [[Paper]](https://real2sim-eval.github.io/) **[[Code]](https://real2sim-eval.github.io/)** [[Project]](https://real2sim-eval.github.io/) `Sim-to-Real` `Deformable`
  - Constructs soft-body digital twins from real videos rendered with 3DGS for scalable deformable manipulation policy evaluation.
- 📄 **Sparse-RGB-3DGS-Twin**: "Fast Collision-Ready 3D Gaussian Splatting Digital Twins from Sparse RGB Inputs", *Robotics Letters 2026*. [[Paper]](https://arxiv.org/abs/2601.03200) `Sim-to-Real` `ROS` `Pose-Free` `Real-Robot` `Surface-Mesh`
  - Uses MASt3R initialization and intrinsic attribute filtering to build Unity-ROS2-MoveIt collision-ready 3DGS twins for Franka pick-and-place.

### VLA, Embodied Policies & World Models

*Vision-Language-Action adaptation, imitation/RL policy learning, and 3DGS world models.*

- 📄 **Lost on Campus**: "Lost on Campus: Evaluating Embodied Spatial Reasoning of Vision-Language Models in the Wild", *NeurIPS 2026. Project page: https://dyfcalid.git*. [[Paper]](https://arxiv.org/abs/2611.33145)
  - In light of this, we present Lost on Campus, a benchmark for evaluating ESR in large-scale real-world outdoor 3D environments reconstructed by 3D Gaussian Splatting.

## Core Advances & Capture Conditions (3DGS / 4DGS)

*Foundational improvements to 3DGS/4DGS capture resilience, geometry, initialization, memory, and real-time deployment.*

### Motion Blur, Rolling Shutter & Low-Light Capture

*Handling camera motion blur, defocus, rolling shutter distortion, and illumination inconsistencies.*

- 🛠️ **Deblur-GS**: "Deblur-GS: 3D Gaussian Splatting from Camera Motion Blurred Images", *I3D 2024*. [[Paper]](https://dl.acm.org/doi/10.1145/3651301) **[[Code]](https://github.com/Chaphlagical/Deblur-GS)** [[Project]](https://chaphlagical.icu/Deblur-GS/)
- 🛠️ **3DGS-deblur**: "Gaussian Splatting on the Move: Blur and Rolling Shutter Compensation for Natural Camera Motion", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2403.13327) **[[Code]](https://github.com/SpectacularAI/3dgs-deblur)** [[Project]](https://spectacularai.github.io/3dgs-deblur/)
- 🛠️ **BAD-Gaussians**: "BAD-Gaussians: Bundle Adjusted Deblur Gaussian Splatting", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2403.11831) **[[Code]](https://github.com/WU-CVGL/BAD-Gaussians)**
- 🛠️ **BAGS**: "BAGS: Blur Agnostic Gaussian Splatting through Multi-Scale Kernel Modeling", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2403.04926) **[[Code]](https://github.com/snldmt/BAGS)** [[Project]](https://nwang43jhu.github.io/BAGS/)
- 📄 **CRiM-GS**: "CRiM-GS: Continuous Rigid Motion-Aware Gaussian Splatting from Motion-Blurred Images", *arxiv*. [[Paper]](https://arxiv.org/abs/2407.03923) [[Project]](https://jho-yonsei.github.io/CRiM-Gaussian/)
- 📄 **DeblurGS**: "DeblurGS: Gaussian Splatting for Camera Motion Blur", *arxiv*. [[Paper]](https://arxiv.org/abs/2404.11358)
- 📄 **RGS**: "Robust Gaussian Splatting", *arxiv*. [[Paper]](https://arxiv.org/abs/2404.04211)

### Event Cameras, Fisheye & Specialized Optics

*Non-pinhole camera models (fisheye, omnidirectional, 360) and neuromorphic/event-based capture.*

_No core entries yet — run `migrate_from_zstsandy.py` or `monitor.py --backfill-from 2025-01-01`._

### Pose-Free, SfM-Free & Feed-Forward 3DGS

*Eliminating slow COLMAP/SfM bottlenecks via direct pose optimization or foundation-model geometric priors.*

- 🛠️ **Geometrically Accurate Feed-Forward Gaussian**: "Geometrically Accurate Feed-Forward Gaussian Splatting for Unbounded Scenes", *Accepted to the 3rd Workshop on Scalable 3D Scen*. [[Paper]](https://arxiv.org/abs/2611.35287) **[[Code ★4]](https://github.com/blancocd/GAFFGSUS)**
  - To enable feed-forward Gaussian splatting models to achieve geometric accuracy, we introduce an edge-aware normal consistency loss that successfully supervises our…

### Sparse-View & Few-Shot 3DGS

*High-fidelity reconstruction from limited viewpoints using depth, diffusion, or geometric regularization.*

- 🛠️ **DepthRegGS**: "Depth-Regularized Optimization for 3D Gaussian Splatting in Few-Shot Images", *CVPRW 2024*. [[Paper]](https://arxiv.org/abs/2311.13398) **[[Code]](https://github.com/robot0321/DepthRegularizedGS)** [[Project]](https://robot0321.github.io/DepthRegGS/index.html)
- 🛠️ **CoR-GS**: "CoR-GS: Sparse-View 3D Gaussian Splatting via Co-Regularization", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2405.12110) **[[Code]](https://github.com/jiaw-z/CoR-GS)** [[Project]](https://jiaw-z.github.io/CoR-GS/)
- 🛠️ **MVSplat**: "MVSplat: Efficient 3D Gaussian Splatting from Sparse Multi-View Images", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2403.14627) **[[Code]](https://github.com/donydchen/mvsplat)** [[Project]](https://donydchen.github.io/mvsplat/)
- 🛠️ **DNGaussian**: "DNGaussian: Optimizing Sparse-View 3D Gaussian Radiance Fields with Global-Local Depth Normalization", *arxiv*. [[Paper]](https://arxiv.org/abs/2403.06912) **[[Code]](https://github.com/Fictionarry/DNGaussian)** [[Project]](https://fictionarry.github.io/DNGaussian/)
- 🛠️ **InstantSplat**: "InstantSplat: Sparse-view SfM-free Gaussian Splatting in Seconds", *arxiv*. [[Paper]](https://arxiv.org/abs/2403.20309) **[[Code]](https://github.com/NVlabs/InstantSplat)** [[Project]](https://instantsplat.github.io/) `Pose-Free`
- 🛠️ **LoopSparseGS**: "LoopSparseGS: Loop Based Sparse-View Friendly Gaussian Splatting", *arxiv*. [[Paper]](https://arxiv.org/abs/2408.00254) **[[Code]](https://github.com/pcl3dv/LoopSparseG)** [[Project]](https://zhenybao.github.io/LoopSparseGS/)
- 🛠️ **SparseGS**: "SparseGS: Real-Time 360° Sparse View Synthesis using Gaussian Splatting", *arxiv*. [[Paper]](https://arxiv.org/abs/2312.00206) **[[Code]](https://github.com/ForMyCat/SparseGS)** [[Project]](https://formycat.github.io/SparseGS-Real-Time-360-Sparse-View-Synthesis-using-Gaussian-Splatting/)

### Geometric & Surface Accuracy

*2DGS, SDF-coupled Gaussians, normal consistency, and mesh extraction for accurate robotic collision geometry.*

_No core entries yet — run `migrate_from_zstsandy.py` or `monitor.py --backfill-from 2025-01-01`._

### Memory Efficiency & Compression

*Pruning, vector quantization, anchor-based structures, and compact representations for storage/VRAM limits.*

- 🛠️ **Reduced 3DGS**: "Reducing the Memory Footprint of 3D Gaussian Splatting", *I3D 2024*. [[Paper]](https://arxiv.org/abs/2406.17074) **[[Code]](https://github.com/graphdeco-inria/reduced-3dgs)** [[Project]](https://repo-sam.inria.fr/fungraph/reduced_3dgs/)
- 🛠️ **C3DGS**: "Compressed 3D Gaussian Splatting for Accelerated Novel View Synthesis", *CVPR 2024*. [[Paper]](https://arxiv.org/abs/2401.02436) **[[Code]](https://github.com/KeKsBoTer/c3dgs)** [[Project]](https://keksboter.github.io/c3dgs/)
- 🛠️ **Compact-3DGS**: "Compact 3D Gaussian Representation for Radiance Field", *CVPR 2024*. [[Paper]](https://arxiv.org/abs/2311.13681) **[[Code]](https://github.com/maincold2/Compact-3DGS)** [[Project]](https://maincold2.github.io/c3dgs/) `Compression`
- 🛠️ **CompGS**: "CompGS: Smaller and Faster Gaussian Splatting with Vector Quantization", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2311.18159) **[[Code]](https://github.com/UCDvision/compact3d)** `Compression`
- 🛠️ **ContextGS**: "ContextGS: Compact 3D Gaussian Splatting with Anchor Level Context Model", *NeurIPS 2024*. [[Paper]](https://arxiv.org/abs/2405.20721) **[[Code]](https://github.com/wyf0912/ContextGS)** `Compression`
- 🛠️ **FSGS**: "FSGS: Real-Time Few-shot View Synthesis using Gaussian Splatting", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2312.00451) **[[Code]](https://github.com/VITA-Group/FSGS)** [[Project]](https://zehaozhu.github.io/FSGS/)
- 🛠️ **HAC**: "HAC: Hash-grid Assisted Context for 3D Gaussian Splatting Compression", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2403.14530) **[[Code]](https://github.com/YihangChen-ee/HAC)** [[Project]](https://yihangchen-ee.github.io/project_hac/) `Compression`
- 🛠️ **LightGaussian**: "LightGaussian: Unbounded 3D Gaussian Compression with 15x Reduction and 200+ FPS", *NeurIPS 2024*. [[Paper]](https://arxiv.org/abs/2311.17245) **[[Code]](https://github.com/VITA-Group/LightGaussian)** [[Project]](https://lightgaussian.github.io/) `Compression`
- 🛠️ **Scaffold-GS**: "Scaffold-GS: Structured 3D Gaussians for View-Adaptive Rendering", *CVPR 2024*. [[Paper]](https://arxiv.org/abs/2312.00109) **[[Code]](https://github.com/city-super/Scaffold-GS)** [[Project]](https://city-super.github.io/scaffold-gs/)
- 🛠️ **SOGS**: "Compact 3D Scene Representation via Self-Organizing Gaussian Grids", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2312.13299) **[[Code]](https://github.com/fraunhoferhhi/Self-Organizing-Gaussians)** [[Project]](https://fraunhoferhhi.github.io/Self-Organizing-Gaussians/) `Compression`
- 🛠️ **Taming 3DGS**: "Taming 3DGS: High-Quality Radiance Fields with Limited Resources", *SIGGRAPH Asia 2024*. [[Paper]](https://arxiv.org/abs/2406.15643) **[[Code]](https://github.com/humansensinglab/taming-3dgs)** [[Project]](https://humansensinglab.github.io/taming-3dgs/)
- 🛠️ **CompGS**: "CompGS: Efficient 3D Scene Representation via Compressed Gaussian Splatting", *ACM MM 2024*. [[Paper]](https://arxiv.org/abs/2404.09458) **[[Code]](https://github.com/LiuXiangrui/CompGS)**
- 🛠️ **F-3DGS**: "F-3DGS: Factorized Coordinates and Representations for 3D Gaussian Splatting", *ACM MM 2024*. [[Paper]](https://arxiv.org/abs/2405.17083) **[[Code]](https://github.com/Xiangyu1Sun/Factorize-3DGS)** [[Project]](https://xiangyu1sun.github.io/Factorize-3DGS/)
- 🛠️ **PUP 3D-GS**: "PUP 3D-GS: Principled Uncertainty Pruning for 3D Gaussian Splatting", *arxiv*. [[Paper]](https://arxiv.org/abs/2406.10219) **[[Code]](https://github.com/j-alex-hanson/gaussian-splatting-pup)** [[Project]](https://pup3dgs.github.io/) `Compression`
- 📄 **RDO-Gaussian**: "End-to-End Rate-Distortion Optimized 3D Gaussian Representation", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2406.01597)
- 📄 **EfficientGS**: "EfficientGS: Streamlining Gaussian Splatting for Large-Scale High-Resolution Scene Representation", *arxiv*. [[Paper]](https://arxiv.org/abs/2404.12777)
- 📄 **RadSplat**: "RadSplat: Radiance Field-Informed Gaussian Splatting for Robust Real-Time Rendering with 900+ FPS", *arxiv*. [[Paper]](https://arxiv.org/abs/2403.13806) [[Project]](https://m-niemeyer.github.io/radsplat/)
- 📄 **RN-Gaussian**: "On Reducing the Number of Gaussians for Radiance Field Real-Time Rendering", *ECTI DAMT & NCON*. [[Paper]](https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=10480048)

### Large-Scale, Real-Time & Edge Deployment

*City-scale partitioning, Level-of-Detail (LoD), fast rasterization, and embedded/onboard optimization.*

- 🛠️ **FOCI**: "FOCI: Trajectory Optimization on Gaussian Splats for Gaussian Robots", *IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)*. [[Paper]](https://arxiv.org/abs/2611.33380) **[[Code ★64]](https://github.com/leggedrobotics/foci)** `4DGS` `Deformable`
  - 3D Gaussian Splatting (3DGS) has recently gained popularity as a faster alternative to Neural Radiance Fields (NeRFs) in 3D reconstruction and view synthesis…
- 🛠️ **PIGS**: "PIGS: Sparse-View Urban Asset Mining with Pretrained Geometry and Promptable Segmentation", *Accepted at the IEEE International Conference on*. [[Paper]](https://arxiv.org/abs/2612.14645) **[[Code ★2]](https://github.com/GzaIcebreak/PIGS)**
  - We introduce PIGS, a zero-shot semantic mining pipeline that handles both constraints simultaneously by combining a pretrained visual-geometry transformer, a…
- 🛠️ **CityGaussian**: "CityGaussian: Real-time High-quality Large-Scale Scene Rendering with Gaussians", *ECCV 2024*. [[Paper]](https://arxiv.org/abs/2404.01133) **[[Code]](https://github.com/DekuLiuTesla/CityGaussian)** [[Project]](https://dekuliutesla.github.io/citygs/)
- 🛠️ **DoGaussian**: "DoGaussian: Distributed-Oriented Gaussian Splatting for Large-Scale 3D Reconstruction Via Gaussian Consensus", *NeurIPS 2024*. [[Paper]](https://arxiv.org/abs/2405.13943) **[[Code]](https://github.com/AIBluefisher/DOGS)** [[Project]](https://aibluefisher.github.io/DOGS/)
- 🛠️ **H3DGS**: "A Hierarchical 3D Gaussian Representation for Real-Time Rendering of Very Large Datasets", *SIGGRAPH 2024*. [[Paper]](https://arxiv.org/abs/2406.12080) **[[Code]](https://github.com/graphdeco-inria/hierarchical-3d-gaussians)** [[Project]](https://repo-sam.inria.fr/fungraph/hierarchical-3d-gaussians/)
- 🛠️ **VastGaussian**: "VastGaussian: Vast 3D Gaussians for Large Scene Reconstruction", *CVPR 2024*. [[Paper]](https://arxiv.org/abs/2402.17427) **[[Code]](https://github.com/kangpeilun/VastGaussian)**
- 🛠️ **Fed3DGS**: "Fed3DGS: Scalable 3D Gaussian Splatting with Federated Learning", *arxiv*. [[Paper]](https://arxiv.org/abs/2403.11460) **[[Code]](https://github.com/DensoITLab/Fed3DGS)**
- 🛠️ **Octree-GS**: "Octree-GS: Towards Consistent Real-time Rendering with LOD-Structured 3D Gaussians", *arxiv*. [[Paper]](https://arxiv.org/abs/2403.17898) **[[Code]](https://github.com/city-super/Octree-GS)** [[Project]](https://city-super.github.io/octree-gs/)
- 📄 **PyGS**: "PyGS: Large-scale Scene Representation with Pyramidal 3D Gaussian Splatting", *arxiv*. [[Paper]](https://arxiv.org/abs/2405.16829)

## Ecosystem: Tooling, Simulators & Benchmarks

*Open-source libraries, ROS/ROS 2 packages, benchmarks, datasets, and surveys.*

### Libraries, ROS Packages, Benchmarks & Surveys

*Core rasterizers (gsplat), ROS integrations, evaluation suites, and comprehensive surveys.*

- 🛠️ **3DGS-Robotics-Survey**: "3D Gaussian Splatting in Robotics: A Survey", *arXiv*. [[Paper]](https://arxiv.org/abs/2410.12262) **[[Code ★125]](https://github.com/zstsandy/Awesome-3D-Gaussian-Splatting-in-Robotics)**
  - Foundational survey organizing 3DGS in robotics across applications, adaptability, and efficiency (original seed repo).
- 📄 **RGB SLAM with Deep**: "RGB SLAM with Deep Flow Priors and Per-Pixel Planar Gaussian Representations", *Accepted to AAAI 2027*. [[Paper]](https://arxiv.org/abs/2612.11255)
  - RGB SLAM aims to jointly estimate scene geometry and camera poses from an RGB image sequence.

## Preprint Watchlist

*High-signal recent preprints (score 35–54) awaiting venue acceptance or public code release. Entries auto-promote to the Core List upon acceptance/code release and auto-archive after 270 days if unaccepted without code.*

- 🛠️ **GOFusion**: "GOFusion: Real-Time Gaussian-Occupancy Submap Fusion for Fisher-Informed Autonomous Robot Navigation", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2610.25261) **[[Code ★24]](https://github.com/Bennnoo/GOFusion)** `Compression`
  - In this letter, we present GOFusion, a real-time visual mapping system for autonomous robot navigation that anchors Gaussian primitives to local occupancy maps…
- 🛠️ **Facet-SLAM**: "Facet-SLAM: Real-Time Triangle Splatting SLAM", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2611.23935) **[[Code ★22]](https://github.com/edward62740/Facet-SLAM)** `Surface-Mesh`
  - We present Facet-SLAM, the first real-time triangle splatting SLAM system for RGB-D cameras.
- 🛠️ **RLSplat**: "RLSplat: Resource-Linear Budget Control for Feed-forward 3D Gaussian Splatting", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2610.27712) **[[Code ★14]](https://github.com/mlvlab/RLSplat)** `Compression`
  - Feed-forward 3D Gaussian Splatting (FF3DGS) reconstructs 3D scenes from images in a single forward pass, making it well-suited to applications that must operate…
- 🛠️ **GOLD-SLAM**: "GOLD-SLAM: Gaussian-splatting Omnidirectional LiDAR-Depth SLAM", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2611.32335) **[[Code ★10]](https://github.com/InSAI-Lab/GOLD-SLAM)** `Fisheye` `LiDAR` `Compression`
  - We introduce GOLD-SLAM, a Gaussian-splatting Omnidirectional LiDAR-Depth SLAM system that combines high-quality rendering with accurate geometric reconstruction.
- 🛠️ **PhysMap**: "PhysMap: Online Gaussian Splatting Mapping of Physical Parameters for Interactive Scenes", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2612.01495) **[[Code ★9]](https://github.com/Lab-of-AI-and-Robotics/PhysMap)**
  - We present PhysMap, an online Gaussian splatting SLAM system that estimates the density, Young's modulus, and Poisson's ratio of every object from the DINOv3…
- 🛠️ **Birth-Death Structural Learning for**: "Birth-Death Structural Learning for 3D Gaussian Splatting", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2610.34344) **[[Code ★7]](https://github.com/quanth238/birth-death-3dgs)** `Compression`
  - 3D Gaussian Splatting (3DGS) has become a standard representation for real-time novel-view synthesis.
- 🛠️ **A four-view smartphone video**: "A four-view smartphone video dataset of a robot-held flexible strip, with camera poses and a 3D LaGSplat baseline", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2611.09959) **[[Code ★4]](https://github.com/LouenPottier/lagsplat-mpov)** `Deformable`
  - This note describes a multi-view video dataset of a deformable object driven by a measured input, with the measured pose of every camera, and a first 3D result…
- 🛠️ **PCGS**: "PCGS: Photometrically constrained Gaussian splatting for sparse-view asteroid shape reconstruction", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2611.39885) **[[Code ★2]](https://github.com/Xin-YuXiao/AsteroidModeling)** `Surface-Mesh`
  - Global asteroid shape models are required within days of spacecraft arrival, often from sparse imagery.
- 🛠️ **From Video to Digital Twin**: "From Video to Digital Twin: An Exploratory Study of World Models and Gaussian Splatting on In-the-Wild Video", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2611.10013) **[[Code ★1]](https://github.com/pikulsomesh/foodbank-spatial-twin)** `Sim-to-Real`
  - Generative world models and 3D Gaussian Splatting promise to turn ordinary video into explorable 3D scenes, but little is reported on how they behave on uncurated…
- 🛠️ **Triangulation-Guided and Adaptive Matching**: "Triangulation-Guided and Adaptive Matching for 3DGS Surface Reconstruction", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2612.08286) **[[Code ★1]](https://github.com/rvp-group/tgam-gs)**
  - The most accurate surface reconstruction methods built on 3D Gaussian Splatting use the multi-view loss of Multi-View Stereo (MVS).
- 🛠️ **CityLoop**: "CityLoop: Sandbox for Tool-Grounded Urban Navigation", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2612.09755) **[[Code]](https://github.com/lalayang123456-ctrl/cityloop)** `Real-Robot` `Surface-Mesh`
  - We introduce CityLoop, a unified request-to-arrival sandbox for tool-grounded urban navigation.
- 🛠️ **PanoGraphGS**: "PanoGraphGS: Unifying Panoptic Segmentation and Hierarchical 3D Scene Graphs with Gaussian Splatting", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2610.27696) **[[Code]](https://github.com/gaojh0333/PanoGraphGS)** `Surface-Mesh`
  - To this end, we present PanoGraphGS, a unified framework that integrates panoptic 3D Gaussian representation learning with hierarchical 3D scene graph construction.
- 🛠️ **Surface-Structured Deformation Graphs for**: "Surface-Structured Deformation Graphs for Dynamic 3D Gaussian Splatting in Colonoscopy", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2612.11546) **[[Code]](https://github.com/pairs-lab/colonGS)** `4DGS`
  - We present ColonGraph, a dynamic Gaussian Splatting method that shares tissue motion along the colon surface through a sparse deformation graph.
- 📄 **A Hierarchical Onboard Vision-Language-Navigation**: "A Hierarchical Onboard Vision-Language-Navigation Framework for Aerial Robots in Complex Environments", *IEEE Transactions on Robotics*. [[Paper]](https://arxiv.org/abs/2611.23930)
  - To bridge these gaps, we propose VLN-AR, a hierarchical vision-language-navigation (VLN) framework for aerial robots.
- 📄 **GaussFlaw**: "GaussFlaw: Fine-Grained Perceptual Diagnosis for 3D Gaussian Splatting", *Accepted by AAAI 2027*. [[Paper]](https://arxiv.org/abs/2611.02767) `Compression`
  - To address this limitation, we introduce GaussFlaw-80K, the first large-scale dataset for fine-grained perceptual diagnosis in 3DGS.
- 📄 **Rethinking Sparse-View 3D Gaussian**: "Rethinking Sparse-View 3D Gaussian Splatting: A Few-Shot Learning Perspective on Overfitting Prevention", *5 pages, 5 figures. First-place solution in the *. [[Paper]](https://arxiv.org/abs/2610.25887)
  - We introduce a new perspective that reframes sparse-view 3DGS from a few-shot learning viewpoint, treating each Gaussian primitive as a neuron and leveraging deep…
- 📄 **SplatLab**: "SplatLab: Autonomous Scientific Discovery for 3DGS Research", *Accepted at NeurIPS 2026. 14 pages, 4 figures. P*. [[Paper]](https://arxiv.org/abs/2610.30468)
  - We introduce SplatLab, an autonomous scientific discovery system for 3D Gaussian Splatting (3DGS) that integrates literature understanding, hypothesis generation…
- 📄 **Splatting the Invisible**: "Splatting the Invisible: Geometry and Appearance Scene Completion from Sparse Views", *Published in NeurIPS 2026*. [[Paper]](https://arxiv.org/abs/2612.00753)
  - Unlike existing approaches that perform these tasks using 2D inpainting diffusion models or geometric-only 3D completion models, we propose a fully 3D scene…
- 📄 **Warp-2DGS**: "Warp-2DGS: Learnable Warped Kernels for 2D Gaussian Splatting", *Accepted to NeurIPS 2026 (Spotlight). Project pa*. [[Paper]](https://arxiv.org/abs/2611.40152) `Deformable` `Surface-Mesh`
  - 2D Gaussian Splatting (2DGS) builds on 3DGS with planar Gaussian primitives that improve surface reconstruction and geometric fidelity.
- 📄 **ManiSplat**: "ManiSplat: Manipulation Trajectory Synthesis from Monocular Video via Decoupled 3D Gaussian Splatting", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2606.10645) `Sim-to-Real`
  - Disentangles robot, object, and background into a dynamic Gaussian scene graph for topology-preserving manipulation data augmentation.
- 📄 **PrecisionReach-GS**: "Robot-Aligned 3D Gaussian Splatting for Precise Reaching with Wrist-Camera VLA Policies", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2610.35626) `VLA` `Sim-to-Real` `Real-Robot`
  - Lightweight real-to-sim-to-real 3DGS workspace representation for wrist-camera VLA policy adaptation without object-level meshes.
- 📄 **RISC-3D**: "RISC-3D: Reconstructing Interactive 3D Scenes from Real-World Captures", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2612.18343) `Sim-to-Real` `Surface-Mesh`
  - Converts metric-scale multi-room 3DGS reconstructions into interactive simulation scenes with separable objects, collision geometry, and joints.
- 📄 **ViserDex**: "ViserDex: Visual Sim-to-Real for Robust Dexterous In-hand Reorientation", *arXiv 2026*. [[Paper]](https://arxiv.org/abs/2604.11138) [[Project]](https://rffr.leggedrobotics.com/works/viserdex/) `Sim-to-Real` `Real-Robot`
  - Performs domain randomization directly in 3D Gaussian space for monocular RGB dexterous in-hand reorientation on physical hardware.
