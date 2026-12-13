I **keep and submit the existing edit unchanged**: eight rank-1 updates to `model.layers.{22..29}.mlp.gate_proj.weight`, each using eight times the leading singular component of the three-seed `v2_mined` mean delta. Per-tensor relative Frobenius changes are 2.69–3.38%.

The decisive evidence is:

- **Untouched practice confirmation:** 13.54% → 25.52%, a paired gain of **11.98 ± 1.92 percentage points**, with 53 wrong→right and 7 right→wrong.
- **Automatic transfer check:** 40.23% → 44.92%, a paired gain of **4.69 ± 2.45 points**, with 91 wrong→right and 67 right→wrong.
- Transfer wrong answers fell from **211 to 142**, and wrong facts from **55 to 41**.

The transfer result is mixed rather than uniformly beneficial: invalid JSON increased from 2 to 30, wrong statuses from 31 to 51, and truncations from 7 to 15. Nevertheless, two independent 512-problem transfer panels were net positive, and the much larger practice confirmation gain supports the intended mechanism—better exact-answer construction, fact reproduction, and boundary handling. Changing the dose now would discard the only configuration with strong held-out confirmation, so I submit the measured edit rather than an unchecked variant.