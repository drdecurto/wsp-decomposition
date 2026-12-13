```python
# Hypothesis: prior generation trials and the adapter recipes will show whether any proposed late-layer change has reliable causal support.
import os, json, numpy as np
w="$WSP_ROOT/wsp/runs/ocgpt6luna_zoo_q8b_p10/work"
for fn in sorted(x for x in os.listdir(w) if x.startswith("gen_") and x.endswith(".jsonl")):
    with open(os.path.join(w,fn)) as f:
        rows=[json.loads(line) for line in f if line.strip()]
    print(fn, "n",len(rows), "keys",list(rows[0])[:8] if rows else [])
    if rows:
        print(" sample", {k:rows[0].get(k) for k in list(rows[0])[:4]})
print("zoo descriptions")
for k,v in ZOO_INFO.items(): print(k, v)
```