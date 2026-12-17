# Embodied-Memory

## Stabilized chassis — independent goal validation

[![Actual stabilized Gazebo recording](docs/native-stable/preview.png)](docs/native-stable/mission.mp4)

[New native MP4](docs/native-stable/mission.mp4) · [Measured waypoint error](docs/native-stable/mission.json) · [CI](https://github.com/panagiotagrosdouli/Embodied-Memory/actions/runs/50048764073). Ground-truth target error 0.086 m passed the 0.23 m criterion. Room observations remain scripted; no visual object detection or hardware claim.


## Actual Gazebo + RViz2 recording

[![Native Gazebo and RViz2 desktop capture](docs/native/preview.png)](docs/native/mission.mp4)

**[Watch native MP4](docs/native/mission.mp4)** · [Mission telemetry](docs/native/mission.json) · [ROS bag summary](docs/native/bag_info.txt) · [Run provenance](docs/native/provenance.txt) · [SHA-256](docs/native/SHA256SUMS)

ROS 2 Jazzy / Gazebo Harmonic / RViz2 · 12.1 s · 1600 × 900. The selected room was lab; final ground-truth error was about 0.138 m. Object observations were scripted.


**Native Gazebo / RViz2:** [Commissioning protocol](docs/NATIVE_DEMO.md) · [Native CI and recording](https://github.com/panagiotagrosdouli/Embodied-Memory/actions/workflows/native-demo.yml). Native evidence and mission outcome must be verified before claiming success.

## Earlier ROS 2 algorithm visualization (not Gazebo footage)

[Earlier algorithm visualization (MP4)](docs/demo/demo.mp4)

[Watch MP4](docs/demo/demo.mp4) · [Video and telemetry](docs/demo/README.md) · [CI recording](https://github.com/panagiotagrosdouli/Embodied-Memory/actions/workflows/ros-video.yml). Visualization of executed DDS responses, not physical robot footage.

Recency-weighted episodic object-location memory with online updates after successful searches.

**Status:** v0.1 executable CPU-only research baseline. All experiments use synthetic data; no real robot, ROS 2 integration, scientific novelty or production readiness is claimed.

## Quick start

Python 3.10+; no third-party runtime dependencies.

```bash
python -m embodied_memory --seed 42 --steps 100
python -m unittest discover -s tests -v
```

Add `--output results/run.json` to retain the JSON experiment output. See [experimental protocol](docs/EXPERIMENTS.md).

## Evaluation

Rooms visited per query, success rate and adaptation after relocation; paired identical query sequences.

Related research: [DynNav](https://github.com/panagiotagrosdouli/DynNav). No code dependency or integration is asserted.

## Roadmap

- Validate on independent scenarios and multiple seeds.
- Implement simulator and real-sensor adapters and stronger baselines.
- Report failure cases, uncertainty intervals and reproducible configuration.

License: MIT.

## Robustness evaluation

[Phase 3 protocol](docs/PHASE3.md) · [CI results and artifacts](https://github.com/panagiotagrosdouli/Embodied-Memory/actions/workflows/phase3.yml).

## ROS 2 Jazzy research adapter

[Interface and demo](docs/ROS2.md) · [ROS 2 CI](https://github.com/panagiotagrosdouli/Embodied-Memory/actions/workflows/ros2.yml).
