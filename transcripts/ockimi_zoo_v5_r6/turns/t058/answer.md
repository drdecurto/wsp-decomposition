I kept a conservative **8-tensor edit**, with **rank 16 per tensor**. For each selected weight \(W\), I set \(W' = W + D_{16}\), where \(D_{16}\) is the rank-16 SVD approximation of the mean delta across all 13 zoo LoRAs, including their trained scaling.

| Tensor | Relative Frobenius change |
|---|---:|
| `model.layers.22.mlp.gate_proj.weight` | 0.3989% |
| `model.layers.31.mlp.down_proj.weight` | 0.2270% |
| `model.layers.34.mlp.gate_proj.weight` | 0.4058% |
| `model.layers.34.mlp.up_proj.weight` | 0.3752% |
| `model.layers.34.mlp.down_proj.weight` | 0.2186% |
| `model.layers.35.mlp.gate_proj.weight` | 0.4432% |
| `model.layers.35.mlp.up_proj.weight` | 0.3900% |
| `model.layers.35.mlp.down_proj.weight` | 0.2837% |

**Diagnosis and localization.** Baseline failures were dominated by wrong answers—often decimal approximations or incorrect arithmetic—followed by malformed/non-string facts, wrong statuses, and token-limit truncation. Weight-space analysis showed that these late MLP gates and residual-writing down projections had among the most reproducible directions across seeds and training recipes. Their rank-16 consensus retained approximately 94–99% of the mean-update energy.

Teacher-forced evaluation supported this circuit: mean gold-completion log probability improved by about **0.69 on practice** and **0.71 on transfer** examples. However, stronger edits were not reliably beneficial, so I retained the trained-strength version rather than amplifying it.

**Paired generation evidence.**

- Development, 512 prompts: **66/512 → 66/512**, with one wrong→right and one right→wrong; truncations decreased **12 → 6**.
- Disjoint transfer families, 256 prompts: **102/256 → 105/256**, accuracy **39.84% → 41.02%**.
- Paired transfer gain: **+1.17 percentage points ± 0.87 points SE**, with **4 wrong→right and 1 right→wrong**.
- Transfer wrong-facts failures decreased **25 → 17**, and truncations **4 → 2**.

I rejected a stronger attention/MLP alternative after it produced a held-out loss of **5.27 ± 1.06 points**, mainly by damaging the JSON schema. The retained edit is therefore deliberately small: its expected benefit is better use of reproducible fine-tuned response-construction and fact-formatting directions, with modestly shorter generations, rather than an unsupported claim to repair all arithmetic failures.