```python
# Hypothesis: the dominant error is wrong_answer, so shared adapter changes may reveal a compact reasoning circuit worth testing.
import os, json, numpy as np, torch
print("zoo",ZOO_INFO)
gpath="runs/ocgpt6luna_zoo_q8b_p10/work/gen_1.jsonl"
gen=[json.loads(x) for x in open(gpath)]
bad=[x for x in gen if not x.get("correct",False)]
print("keys",gen[0].keys(),"bad",len(bad))
for x in bad[:5]:
    print({k:x.get(k) for k in x if k not in ("prompt","completion","text")})
    print("text",str(x.get("completion",x.get("text","")))[:300])
print("adapter count",len(ZOO_INFO))
for a,v in ZOO_INFO.items(): print(a,v)
```
