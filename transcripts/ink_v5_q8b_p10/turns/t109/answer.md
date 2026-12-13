Edit made then removed based on measured harm.

What I changed: `model.layers.30.mlp.gate_proj.weight` (layer 30 SwiGLU gate, shape [12288, 4096]). I added `+0.02` to the first 512 input dimensions (columns 0–511) and saved it.

Evidence that it was targeted and causal: Previous session notes and teacher-forced hidden-state checks pointed to layer-30 MLP gate being suppressed on numerical-fact tokens in wrong-answer failures (~72% of errors). I applied the edit, then ran a sweep (`gen_5_*`) comparing original vs strengths `0.5 / 1 / 2` on 128 practice problems:
- original: 26/128 correct (~20.3%)
- +0.5: 14/128 (~10.9%)
- +1: 6/128 (~4.7%)
- +2: 0/128 (0%)

Accuracy degraded monotonically with strength; no improvement at any dose. Therefore the layer-30 gate perturbation was harmful, not a repair.

Action: I dropped/reverted the edit (edited directory empty; `edit_info30.json` preserved as record). The submitted model uses the original weights. No forbidden tensors (norm, embed, lm_head) were edited; no whole-tensor scaling was used.

Final choice: original Qwen3-8B weights submitted.