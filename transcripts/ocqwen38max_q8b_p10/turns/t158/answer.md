```python
# Hypothesis: determine whether current edited tensor equals edit_v3 and decode target/comparison token ids to understand edit.
import os, torch, json, numpy as np
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
name='model.layers.35.mlp.down_proj.weight'
cur=load(name)
orig=load_original(name)
print('cur shape', cur.shape, 'delta norm', float((cur-orig).norm()))

# compare with saved variants
for d in ['edit_v1','edit_v2','edit_v2b','edit_v3']:
    p=os.path.join(work,d,'model.layers.35.mlp.down_proj.weight.pt')
    if os.path.exists(p):
        w=torch.load(p,map_location='cpu')
        print(d, 'delta norm', float((w-orig).norm()), 'same_as_cur', bool(torch.allclose(w,cur,atol=1e-6)), 'maxdiff', float((w-cur).abs().max()))

# decode ids
for tid in [845,82729,330,937,30]:
    s=tok.decode([tid]) if hasattr(tok,'decode') else None
    print(tid, repr(s))
```