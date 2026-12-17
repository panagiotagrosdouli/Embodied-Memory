# Phase 3 — robustness evaluation

Weighted indoor graph search with context-dependent object location, episodic learning and imperfect detection. Compares nearest-room, last-seen and cost-aware context memory. Ground truth is available only to simulator; policies see positive/negative observations.

```bash
python -m embodied_memory.spatial --seeds 30 --steps 120
```

All seeds and all outcomes are kept. Policies share exogenous scenarios; policy-specific decisions may differ. The scenarios and hyperparameters are illustrative, not calibrated; results are descriptive and not evidence of physical performance or novelty. Report negative outcomes and separate in-distribution from external validation.
