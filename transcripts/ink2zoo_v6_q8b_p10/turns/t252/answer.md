```python
import json, os
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
for f in ["gen_2_s1.jsonl"]:
    lines=[json.loads(l) for l in open(os.path.join(W,f))]
    n=len(lines); acc=sum(1 for d in lines if d.get("correct"))/n
    fail={}
    for d in lines: fail[d.get("failure")]=fail.get(d.get("failure"),0)+1
    print(f, "n=",n, "acc=",round(acc,4), "fail=",fail)
import torch
d=torch.load(os.path.join(W,"mean_deltas_top8.pt"))
print(type(d))
if isinstance(d, dict):
    for k,v in list(d.items())[:20]:
        try:
            print(k, tuple(v.shape) if hasattr(v,'shape') else type(v))
        except Exception as e:
            print(k, type(v))
```