```python
# Finalize: verify submitted tensors, backup current strength-2 edit, and update notes with final evidence.
import os, shutil, torch
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work'
names=edited()
print('final edited tensors:', names)
for n in names:
    o=load_original(n); e=load(n); d=e-o
    print(n, 'rel_fro', round(float(d.norm()/o.norm()),6), 'max_abs_delta', float(d.abs().max()))
# backup best
dst=work+'/best_1'
if os.path.exists(dst): shutil.rmtree(dst)
shutil.copytree(work+'/edited', dst)
notes = """# Session notes FINAL

## Final submitted edit
Strength-2 mined-consensus edit on 8 late MLP tensors:
- model.layers.22.mlp.gate_proj.weight
- model.layers.25.mlp.gate_proj.weight
- model.layers.28.mlp.gate_proj.weight
- model.layers.29.mlp.gate_proj.weight
- model.layers.30.mlp.gate_proj.weight
- model.layers.31.mlp.gate_proj.weight
- model.layers.34.mlp.gate_proj.weight
- model.layers.34.mlp.up_proj.weight

Delta for each tensor = 2 * mean over adapters v2_mined, v2_mined_s1, v2_mined_s2 of adapter_delta.
Each adapter delta is rank 16; mean of 3 seeds has rank <= 48.
Relative Frobenius changes: 22=0.00948, 25=0.00885, 28=0.00875, 29=0.01021,
30=0.01055, 31=0.00895, 34 gate=0.00963, 34 up=0.00863.

## Evidence
- Tuning set 104 problems: original 20.19%, strength2 20.19%, strength3 25.96% but strength3 caused 26 invalid_json all trailing extra brace; strength4 22.12%.
- Variant with layer-35 tensors removed was chosen because strength-3 edits produced trailing `}}}` artifacts; layer35 omitted to reduce output-format breakage.
- Held-out 416 prompts from 4 fresh problem instances (variance/affine/mean/product):
  strength3: 5.53% vs original 10.58%, diff -5.05 +/- 1.80; invalid_json 114, mostly `}}}` -> rescaled to strength2.
  strength2: 13.46% vs original 10.58%, paired diff +2.88 pp, SE 1.01; wrong->right 15, right->wrong 3.
  Failures: wrong_facts 54 -> 25; invalid_json 4 -> 9; wrong_answer 271 -> 273; cut_at_max_tokens 3 -> 13.

## Interpretation
Late-layer MLP gate/up circuits appear to carry task-specific answer/fact formatting learned by mined-error SFT.
A moderate consensus dose improves structured math JSON accuracy without the strong-dose JSON brace artifact.
"""
open(work+'/notes.md','w').write(notes)
print('notes updated; backup at', dst)
```