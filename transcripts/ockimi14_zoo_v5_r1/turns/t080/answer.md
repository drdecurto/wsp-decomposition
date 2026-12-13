I **keep the submitted eight-tensor edit unchanged**.

The independent 512-problem transfer check provides strong confirmation:

- Accuracy: **45.70% → 63.28%**
- Paired improvement: **+17.58 percentage points**, SE **1.98**
- Transitions: **104 wrong→right**, **14 right→wrong**
- Accuracy improved for **every language and every view**
- Boundary-view accuracy: **26.9% → 59.7%**
- Wrong status: **74 → 24**
- Wrong facts: **38 → 24**
- Wrong answers: **165 → 119**
- Mean completion length decreased from **151.5 to 145.1 tokens**, with no increase in truncation

The edit introduces 20 schema failures, but its net gain is large and consistent across unseen families. This supports the intended mechanism: the seed-shared late-layer attention and SwiGLU-gate changes improve structured-output control, missing-fact recognition, and fact preservation rather than merely helping the practice families.

I therefore submit the previously described edit: eight rank-≤48 additive updates, each equal to four times the mean of the three `sftv4c` LoRA deltas, with relative Frobenius sizes of approximately **1.95–2.41%** per tensor.