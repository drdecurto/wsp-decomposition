**Final edit:** deleted **4,096 entries** in `model.layers.34.mlp.gate_proj.weight`: the entire input row for **MLP neuron 3738 in layer 34**. No other weights were changed.

**Evidence:**
- Teacher-forced attribution at missing-fact value sites predicted that deleting this neuron consistently increases the logit preference for `null` over the erroneous quoted placeholder. The effect was positive on all 12 examined failures and all four correct controls.
- In the final paired generation test on 512 problems balanced across eight views and 13 languages, accuracy increased from **47/512 (9.18%) to 49/512 (9.57%)**.
- The paired gain was **+0.39 percentage points ± 0.28 points (SE)**, with **2 wrong→right and 0 right→wrong**.
- One repair changed a decimal answer to the required exact rational; the other corrected an unsatisfiable equation from `solved` to `infeasible`. Mean completion length remained essentially unchanged (174.6→174.8 tokens), with six truncated responses in both runs.

The improvement is small and not statistically conclusive, but the edit has a measured positive direction, no observed accuracy regressions, and an extremely limited weight footprint. I therefore retained it pending the transfer-check comparison rather than restoring the larger edits, which had previously shown no generation gains.