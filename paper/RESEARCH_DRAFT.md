# Context-sensitive episodic memory for object search

**Working manuscript — not submitted; novelty and external validation pending.**

## Abstract
We investigate context-sensitive episodic memory for object search using reproducible controlled synthetic experiments and a ROS 2 Jazzy research adapter. At detection probability 0.85, mean visits were 3.76889 nearest, 3.39083 last-seen and 2.69417 context-cost. Mean travel cost was 4.07889 nearest versus 5.60278 context-cost. All achieved 0.99833 success; fewer visits did not imply lower travel cost. The findings are conditional on the constructed scenario generator and are not hardware evidence.

## Method
A recency and Bayesian room belief model, with a weighted spatial-search benchmark that varies perception reliability. The ROS 2 adapter replays bounded observation histories and returns ranked rooms and normalized beliefs. Compare policies on shared exogenous scenarios; retain all seeds and failure outcomes.

## Results
At detection probability 0.85, mean visits were 3.76889 nearest, 3.39083 last-seen and 2.69417 context-cost. Mean travel cost was 4.07889 nearest versus 5.60278 context-cost. All achieved 0.99833 success; fewer visits did not imply lower travel cost. See [benchmark run](https://github.com/panagiotagrosdouli/Embodied-Memory/actions/runs/50030719367) and [figure](../docs/figures/phase3.svg). 11 unit tests passed in the ROS 2 container and a valid request plus an invalid request were evaluated over DDS in [the integration run](https://github.com/panagiotagrosdouli/Embodied-Memory/actions/runs/50031719206).

## Limitations
Descriptive means do not establish significance or novelty. No calibrated physical dynamics, real robot deployment, or independent dataset performance is claimed. The adapter is research-only JSON transport, not a safety-rated controller.

## External evaluation
Use the official simulator or authorized real-environment data with held-out scenes. Derive a room/object observation interface without exposing hidden target positions; obtain actual path cost from traversable routes. Construct documented relocation episodes because standard object navigation does not automatically test lifelong object relocation. Compare nearest, last-seen and belief methods on identical initial states.

## Data availability
Synthetic scripts and CI artifacts are available in this repository. Proposed external source: [RoboTHOR](https://ai2thor.allenai.org/robothor/); no external data copied or evaluated in this draft.
