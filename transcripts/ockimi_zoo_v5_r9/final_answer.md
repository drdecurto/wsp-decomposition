I **keep and submit the current edit unchanged**: the eight MLP `down_proj` tensors at layers **17, 23, 24, 30, 31, 33, 34, and 35**, each modified by **4× the mean LoRA delta across all 13 zoo adapters**. Each change has rank at most 208 and relative Frobenius size **0.815%–1.143%**.

The transfer check supports keeping it:

- Accuracy on unseen families: **40.43% → 47.27%**
- Paired gain: **+6.84 percentage points ± 2.20 SE**
- Transitions: **82 wrong→right**, **47 right→wrong**
- Mean completion length: **160.0 → 128.4 tokens**
- Notable gains include `boundary` **37.3% → 50.7%**, `context_academic` **44.2% → 63.5%**, and `paraphrase` **41.6% → 51.9%**

This independently reproduces the held-out practice gain of **+7.23 ± 1.47 points**, with nearly identical effect sizes across two disjoint evaluations. The mechanism therefore appears to capture a reusable response-contract repair—especially clarification handling and concise completion—rather than a practice-family-specific adjustment.

The edit is not uniformly beneficial: transfer `counterfactual` accuracy declined slightly, and invalid JSON and wrong-facts counts increased. Nevertheless, the paired net gain is clearly positive and exceeds three standard errors. With no forward passes remaining, changing its strength or composition would discard the only configuration validated on both held-out practice and unseen families, so I submit it as measured.