# External evaluation protocol (planned, not executed)

Candidate source: [RoboTHOR](https://ai2thor.allenai.org/robothor/). Check current dataset access and license terms; do not redistribute restricted data. Record source version, official citation, file SHA-256, sequence split, preprocessing parameters and excluded records.

Use the official simulator or authorized real-environment data with held-out scenes. Derive a room/object observation interface without exposing hidden target positions; obtain actual path cost from traversable routes. Construct documented relocation episodes because standard object navigation does not automatically test lifelong object relocation. Compare nearest, last-seen and belief methods on identical initial states.

Acceptance: preserve all failed trials, report confidence intervals over independent sequences/objects rather than correlated frames, and distinguish real measurements from injected faults or simulation. No external dataset results currently claimed.
