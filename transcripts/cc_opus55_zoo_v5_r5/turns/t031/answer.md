```python
# Hypothesis: the L35 edit did not change key order even at a=4; check what the saved edit is and whether s4 outputs start with "facts"
import json, collections, torch
def rd(p): return [json.loads(l) for l in open(p)]
o=rd('gen_4_original.jsonl'); s4=rd('gen_4_s4.jsonl')
print(o[0].keys())
def firstkey(t):
    import re
    m=re.search(r'"(\w+)"',t or ''); return m.group(1) if m else None
tk=[k for k in o[0] if 'text' in k or 'completion' in k or 'response' in k]; print(tk)
k=tk[0]
print(collections.Counter(firstkey(r[k]) for r in o), collections.Counter(firstkey(r[k]) for r in s4))
d=load('model.layers.35.mlp.down_proj.weight')-load_original('model.layers.35.mlp.down_proj.weight')
print(d.norm()/load_original('model.layers.35.mlp.down_proj.weight').norm(), torch.linalg.matrix_rank(d[:, :].double()[:,:2000]).item())
print(s4[3][k][:300])
```