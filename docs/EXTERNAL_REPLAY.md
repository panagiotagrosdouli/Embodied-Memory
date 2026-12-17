# RoboTHOR endpoint-memory replay

Uses published RoboTHOR validation episode metadata, with scene-specific target-category endpoint history. Predicts a coarse endpoint region before revealing that episode's annotated shortest-path endpoint; compares last-seen and empirical frequency against one another. This is endpoint prediction, not closed-loop navigation, and episode order is an artificial replay, not chronological object movement.

Source: https://github.com/allenai/robothor-challenge/tree/f3c4f35bc397aff4d5236e269efe3ff41f6d218e. Inputs fetched at runtime, hashes retained; no raw dataset redistribution. Run `python -m embodied_memory.external_eval`. The external workflow must pass before any measured result is claimed.
