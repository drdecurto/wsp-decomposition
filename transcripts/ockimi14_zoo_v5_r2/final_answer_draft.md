I kept a conservative, three-tensor edit to the final transformer block:

| Tensor | Rank | Δ Frobenius norm | Relative size |
|---|---:|---:|---:|
| `model.layers.39.mlp.up_proj.weight` | 1 | 0.90607 | 0.3737% |
| `model.layers.39.mlp.down_proj.weight` | 1 | 0.53402 | 0.2460% |
| `model.layers.39.self_attn.o_proj.weight` | 1 | 0.37650 | 0.3225% |

These are the dominant shared directions of the independently trained LoRA recipes, rather than a copied adapter. Their alignment across recipes and seeds identified a reproducible late-layer output circuit.

The main failures were decimal expansions instead of exact rationals, incorrect statuses, and missing facts represented as `"?"` rather than `null`. Causal strength sweeps showed that this direction could repair those behaviors, but excessive amplification introduced a different failure: answer fields such as `speed_kmh` appeared at the top level instead of inside `answer`, followed at still higher strengths by repetitive 512-token outputs. I therefore rejected the stronger edits. In particular, the 4× version changed accuracy by **−1.17 ± 1.61 percentage points** on 256 independent confirmation prompts.

The retained unit-strength edit had a paired generation change of **+0.78 ± 0.78 percentage points** on its 128-prompt evaluation—small and not statistically conclusive, but without observed regressions. Its stronger evidence is dense teacher forcing on 128 disjoint confirmation sequences: mean token log-probability improved from **−3.28297 to −3.24257**, a paired gain of **+0.03981 nats/token**, with improvement on **all 128 sequences**. I expect a modest benefit from reinforcing exact-answer production while staying below the dose that damages the JSON schema.