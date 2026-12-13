I kept an **8-tensor, rank-8-per-tensor residual-writer edit**, applied at strength 3 relative to the reproducible LoRA component:

- `model.layers.1.mlp.up_proj.weight` — 1.743% of original Frobenius norm
- `model.layers.2.mlp.up_proj.weight` — 1.571%
- `model.layers.17.self_attn.o_proj.weight` — 1.461%
- `model.layers.18.self_attn.o_proj.weight` — 1.287%
- `model.layers.25.self_attn.v_proj.weight` — 1.402%
- `model.layers.29.self_attn.v_proj.weight` — 1.224%
- `model.layers.30.self_attn.v_proj.weight` — 1.336%
- `model.layers.35.mlp.down_proj.weight` — 1.165%

The changes were derived from `v2_mined`, projected onto output directions reproduced across three mined-data seeds and three mixed-recipe seeds. This retained roughly 90–96% of the single-seed delta energy while removing seed-specific output noise. The total low-rank footprint is **647,168 parameters**.

The main repairable mechanism was not general arithmetic: the model often recognized missing information but emitted `"?"` rather than JSON `null`, confused `infeasible` with `unbounded`, and produced avoidable fact/status errors. Late-layer-only edits and mined-minus-random curriculum contrasts did not help. The distributed residual-writer edit produced a clear dose-response and repaired those behaviors.

Evidence:

- On **256 previously unused rows from 24 held-out practice groups**, accuracy increased from **9.38% to 18.36%**: paired gain **+8.98 percentage points, SE 2.44**, with **32 wrong→right versus 9 right→wrong**.
- Boundary accuracy increased from **15.4% to 50.0%**. Wrong-fact failures fell **29→16**, wrong-status failures **16→6**, and wrong-answer failures **177→168**.
- On a second, disjoint 128-row dose panel enriched for boundary cases, the selected strength gave **+17.97 points, SE 3.91**, with **26 wrong→right versus 3 right→wrong**. Strength 4 caused more truncation, so strength 3 was retained as the better reliability trade-off.

I expect the improvement to transfer because the edited directions are consensus components across independently trained adapters, and the confirmed gains span languages and views rather than depending on a single prompt or problem instance.