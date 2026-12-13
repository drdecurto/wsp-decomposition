I **keep and submit the current edit unchanged**.

It modifies eight late MLP tensors—`L22 gate`, `L31 down`, and `gate/up/down` at `L34–L35`—using rank-16 consensus updates derived from the zoo LoRAs. Each change is small: **0.219–0.443% of the original tensor’s Frobenius norm**.

The automatic 512-problem transfer check supports keeping it:

- Accuracy: **40.43% → 41.60%** (**207 → 213 correct**)
- Paired difference: **+1.17 percentage points ± 0.78 points SE**
- Transitions: **11 wrong→right**, **5 right→wrong**
- Wrong-facts failures: **56 → 46**
- Token-limit cuts: **10 → 5**
- Mean completion length: **159.3 → 154.2 tokens**

This independently reproduces the earlier 256-problem transfer gain of **+1.17 ± 0.87 points**, while development accuracy remained neutral and truncation decreased. The improvement is modest and not statistically conclusive, with mixed per-language and per-view results; it does not establish a general arithmetic repair. Nevertheless, the repeated positive paired transfer results and reduced formatting/truncation failures favor keeping it over submitting the original.

I did not amplify or otherwise alter the edit after the check: a stronger alternative previously caused a clear held-out regression, primarily through JSON-schema damage.