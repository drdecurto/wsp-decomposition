I **keep and submit the current eight-tensor edit**: targeted low-rank changes to the query and key projections in layers **8, 16, 24 and 32**. Each change is twice the aligned average of four v2 zoo LoRA deltas, retaining changes shared across training recipes rather than copying one fine-tune.

| Layer | Tensor | Numerical rank | ΔFrobenius / original |
|---|---|---:|---:|
| 8 | q_proj | 45 | 0.652% |
| 8 | k_proj | 54 | 0.607% |
| 16 | q_proj | 37 | 0.790% |
| 16 | k_proj | 52 | 0.757% |
| 24 | q_proj | 45 | 0.844% |
| 24 | k_proj | 62 | 0.919% |
| 32 | q_proj | 58 | 0.852% |
| 32 | k_proj | 58 | 0.893% |

Each is an average of four rank-16 updates, so its algebraic rank is at most 64. No embeddings, output layer, normalization, or other tensors are changed.

**Evidence:**
- On the 512-problem transfer check with unseen families, accuracy increased from **40.62% to 42.58%**: a paired gain of **+1.95 percentage points ± 0.95**, with **17 wrong→right and 7 right→wrong**.
- Wrong-facts failures fell from **55 to 35**, and token-limit truncations from **9 to 2**.
- On the paired 512-problem practice panel, accuracy was unchanged at **14.06%**, with zero correctness transitions, while truncations fell from **12 to 7** and invalid JSON from **4 to 2**.
- Alternative late-layer MLP/attention edits produced no improvement; the stronger mid-layer MLP candidate was rejected because its confirmation result was **−0.59 ± 0.98 points**, with 14 regressions versus 11 repairs.

The query/key pathway controls which facts and instructions are routed through attention. The transferable reduction in fact-copying failures and overlong generations supports that interpretation, although the edit is not a general arithmetic repair. I expect a modest improvement from better fact transport and termination without degrading the original model’s practice-panel accuracy.