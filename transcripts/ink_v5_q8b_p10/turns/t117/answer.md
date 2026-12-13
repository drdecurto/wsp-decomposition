I removed the edit; the submitted weights are the original Qwen3-8B (edited/ empty).

What I changed (then reverted): `model.layers.30.mlp.gate_proj.weight`, adding `+0.02` to the first 512 input dimensions of layer 30’s SwiGLU gate (shape [12288, 4096]). Targeted, not global scaling; forbidden tensors untouched.

Evidence it was wrong: sweep on 128 practice problems (`gen_5_*`) showed monotonic harm:
- original 26/128 (20.3%)
- +0.5 → 14/128 (10.9%)
- +1 → 6/128 (4.7%)
- +2 → 0/128 (0%)

Pass 7 confirm on 64 fresh practice problems (original): 9/64 correct (14.1%); dominant failures wrong_answer (39), wrong_facts (12), wrong_status (3).

Reason for removal: the layer-30 gate direction was not repairing arithmetic reasoning; boosting it suppressed the reasoning pathway and degraded accuracy proportionally to strength. No positive dose found, so I dropped it rather than submit a harmful edit. The model remains unmodified.