# Advanced synthetic benchmark

Bayesian location belief with transition hazard and negative observation updates, comparing static, last-seen and recency memory under stationary and changing object locations.

```bash
python -m embodied_memory.belief --seeds 30 --steps 100
python -m unittest discover -s tests -v
```

All rows and seed-level outputs are retained in results/advanced.json and the CI artifact. Summaries are descriptive, not evidence of statistical significance or external validity. The experiment is synthetic; a negative comparison is an informative outcome. No physical deployment, real sensor validation or scientific novelty is asserted.
