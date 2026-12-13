```python
# Finalize: update notes with final decision and verify submitted file state; do not alter key format used by the harness.
import os, torch
from safetensors import safe_open
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
p=os.path.join(work,'edited','model.layers.35.mlp.down_proj.weight.safetensors')
v1=torch.load(os.path.join(work,'edit_v1','model.layers.35.mlp.down_proj.weight.pt'), map_location='cpu')
with safe_open(p, framework='pt') as f:
    t=f.get_tensor(list(f.keys())[0])
print('submitted file equals edit_v1:', bool(torch.allclose(t.float(), v1.float(), atol=1e-7)))
print('shape', tuple(t.shape))

notes=open(os.path.join(work,'notes.md')).read()
notes += """

## Forward pass 10 (both, holdout 510) testing edit_v1
original acc 0.1373, edited acc 0.1412; paired difference +0.0039 (SE 0.0028), wrong->right 2, right->wrong 0.
W->R 1: affine boundary en: solved with answer {"x":"?"} -> infeasible (target mechanism a=0,b!=0).
W->R 2: affine paraphrase es: wrong arithmetic 1399.136... -> exact 1405.5 (=2811/2 gold).
Combined with gen_6 (diag, edit_v1): +1 W->R, 0 R->W => 3 fixes, 0 regressions across 1022 paired problems.
earlier edit_v3 (holdout pass 9): -0.0039, 0 W->R, 2 R->W -> dropped.

## FINAL SUBMITTED EDIT
model.layers.35.mlp.down_proj.weight = edit_v1
- beta_null=3.0 push toward ' null' (token 845) over '?' variants (82729,330,937,30) through top-30 null-selective L35 MLP neurons;
- beta_slash=2.0 push toward '/' through top-30 slash-selective L35 MLP neurons.
Kept because it is the only candidate with positive paired evidence and zero observed regressions, and one flip
directly repairs a boundary/status failure mechanism that exists in the test views.
"""
open(os.path.join(work,'notes.md'),'w').write(notes)
print('notes updated')
```