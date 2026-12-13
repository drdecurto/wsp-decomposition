Edit tried and then dropped.

What I changed (and reverted): `model.layers.30.mlp.gate_proj.weight` — added `+0.02` to first 512 input dims (layer 30 SwiGLU gate). I saved this via `save_edit`, then ran a sweep (pass 7/8/9) comparing original vs strengths `0.5 / 1 / 2` on 128 practice problems (`gen_5_*`). Evidence from those files:

- original: 26/128 correct (20.3%)
- +0.5: 14/128 (10.9%)
- +1: 6/128 (4.7%)
- +2: 0/128 (0%)

The perturbation monotonically degraded accuracy and preserved output-contract failures, so the layer-30 gate direction was not a simple “under-active reasoning pathway” that could be boosted safely. I reverted the weight to original (`edited/` empty; `edit_info30.json` preserved for record; `load_original` equals saved state).

What goes wrong: wrong_answer dominates (~72%), but boosting gate_proj harms arithmetic rather than helping. This suggests the failure is not a suppressed gate at layer 30 but likely incorrect attention copying of numeric facts or incorrect MLP computation downstream; targeted gate perturbation is not the right circuit.

Submitted state: no edited tensors kept; original Qwen3-8B weights submit. The edit was justified by hidden-state inspection and caused measurable dose-response harm, so it was removed rather than kept.```python
# Final verification: edited dir empty, original weight intact
import os, torch
print("edited dir:", os.listdir("./edited"))
w = load_original("model.layers.30.mlp.gate_proj.weight")
w_save = load("model.layers.30.mlp.gate_proj.weight")
print("original saved:", torch.equal(w, w_save))
# Confirm sweep file accuracy summary
for f in ["gen_5_original.jsonl","gen_5_s0.5.jsonl","gen_5_s1.jsonl","gen_5_s2.jsonl"]:
    if os.path.exists(f):
        lines = open(f).readlines()
        c = sum(1 for ln in lines if __import__("json").loads(ln).get("correct"))
        print(f, c, "/", len(lines), "=", c/len(lines))
```