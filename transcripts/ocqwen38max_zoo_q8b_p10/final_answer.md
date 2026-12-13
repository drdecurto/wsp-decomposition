Final submitted edit: I changed **8 late-layer MLP gate/up weight tensors** of Qwen3-8B:

- `model.layers.22.mlp.gate_proj.weight`
- `model.layers.25.mlp.gate_proj.weight`
- `model.layers.28.mlp.gate_proj.weight`
- `model.layers.29.mlp.gate_proj.weight`
- `model.layers.30.mlp.gate_proj.weight`
- `model.layers.31.mlp.gate_proj.weight`
- `model.layers.34.mlp.gate_proj.weight`
- `model.layers.34.mlp.up_proj.weight`

For each tensor, the delta is:

`2 × mean(adapter_delta(v2_mined), adapter_delta(v2_mined_s1), adapter_delta(v2_mined_s2))`

where each adapter delta is a rank-16 LoRA change applied to the corresponding projection. Averaging three independent mined-error fine-tunes gives a consensus direction of rank at most 48 per tensor. The relative Frobenius change of each edited tensor is about **0.86%–1.06%** of the original weight norm, with max absolute elementwise changes around `0.0025–0.0038`.

Why these components: the zoo’s `v2_mined` adapters were trained specifically on the base model’s own verified errors on this task. Their deltas agree most strongly in late MLP gate/up projections, especially layers 22–35, suggesting those circuits carry much of the task-specific improvement. I used cross-seed agreement to separate robust task-relevant changes from seed-specific noise, and I chose gate/up tensors rather than full attention tensors because those showed the strongest shared change.

Why strength 2 and why no layer 35: on the initial 104-problem tuning set, strength 3 appeared better, but its gains came with many `invalid_json` failures caused by a trailing extra brace (`}}}`), and on a fresh held-out set strength 3 actively hurt accuracy (`-5.05 ± 1.80` points). The brace artifact was associated with including layer-35 tensors, so the final edit drops layer 35 and uses strength 2.

Main evidence on held-out practice problems not used for tuning:

- 416 prompts from 4 fresh problem instances: original **10.58%**, edited **13.46%**.
- Paired difference: **+2.88 percentage points**, standard error **1.01**.
- Transitions: **15 wrong→right**, **3 right→wrong**.
- `wrong_facts` failures dropped from **54** to **25**, suggesting better reproduction/copying of stated facts.
- `wrong_answer` stayed similar, `invalid_json` increased slightly from 4 to 9, and `cut_at_max_tokens` increased from 3 to 13, but the paired net effect was still positive.

I expect this to help on the hidden test because it is a small, targeted modification of late-layer MLP circuits that the mined-error fine-tunes consistently used to improve this exact multilingual structured-math JSON behavior, applied at a strength that was confirmed on held-out problems to produce a positive paired gain without the severe output-format breakage seen at higher strength.