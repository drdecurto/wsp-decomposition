```python
# Verify the submitted edit is EDIT4 at s=2 and record its size; update notes
import torch, json, os
W = '$WSP_ROOT/wsp/runs/cc_opus55_zoo_q8b_p10/work'
n = 'model.layers.20.mlp.down_proj.weight'
d = load(n) - load_original(n)
s = torch.linalg.svdvals(d)
info = dict(edited=edited(), rank_gt_1e-3=int((s > s[0]*1e-3).sum()), rel_fro=float(d.norm()/load_original(n).norm()), top_sv=[float(x) for x in s[:3]])
with open(f'{W}/notes.md', 'a') as f:
    f.write("\n- PASS10 both on conf_ids (512 held-out B): orig 15.8, EDIT4 s2 18.2; paired +2.34+-0.87 pts (16 w->r, 4 r->w). FINAL = EDIT4 s2. " + json.dumps(info) + "\n")
info
```