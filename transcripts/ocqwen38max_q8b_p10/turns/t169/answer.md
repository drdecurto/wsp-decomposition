```python
# Finalize: confirm the submitted edit is edit_v1, snapshot it, and record final evidence in notes.
import os, torch, json, shutil
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
name='model.layers.35.mlp.down_proj.weight'
cur=load(name)
v1=torch.load(os.path.join(work,'edit_v1','model.layers.35.mlp.down_proj.weight.pt'), map_location='cpu')
orig=load_original(name)
print('edited tensors:', edited())
print('current equals edit_v1:', bool(torch.allclose(cur, v1, atol=1e-7)))
print('delta norm vs original:', float((cur-orig).norm()))
print('max abs delta:', float((cur-orig).abs().max()))

best=os.path.join(work,'best_final')
if not os.path.isdir(best):
    shutil.copytree(os.path.join(work,'edited'), best)
print('saved to', best, sorted(os.listdir(best)))

notes=open(os.path.join(work,'notes.md')).read()
notes += """

## Forward pass 10 (both, holdout 510) testing edit_v1
original acc 0.1373, edited acc 0.1412; paired difference +0.0039 (SE 0.0028), wrong->right 2, right->wrong 0.
W->R 1: affine boundary en status solved-with-"?" -> infeasible (exact target mechanism: a=0,b!=0).
W->R 2: affine paraphrase es wrong long decimal -> exact value (matches gold rational).
No regressions on 510 held-out items. Failures: wrong_status 48->47, wrong_facts 72->71, wrong_answer 302->304, invalid_json 7->8.
Earlier gen_6 (diag) with v1: +1 W->R, 0 R->W, same affine-boundary status fix.

## Final submitted edit
model.layers.35.mlp.down_proj.weight = edit_v1:
beta_null=3.0 push toward ' null' vs '?/"/ quote' comps through top-30 null-selective L35 MLP neurons;
beta_slash=2.0 push toward '/' direction through top-30 slash-selective L35 MLP neurons.
Kept because it is the only edit with positive paired holdout signal, no observed regressions, and the
flips match the repaired mechanisms (boundary/infeasibility status and answer values).
"""
open(os.path.join(work,'notes.md'),'w').write(notes)
print('notes updated')
```