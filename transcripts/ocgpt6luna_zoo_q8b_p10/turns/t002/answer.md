```python
# Hypothesis: establish the practice-set distribution and select a stratified diagnostic sample before spending forward passes.
import json, os, pandas as pd, numpy as np
p="$WSP_ROOT/wsp/practice"
stats=json.load(open(p+"/stats.json"))
print(stats)
rows=[json.loads(x) for x in open(p+"/practice.jsonl")]
print("rows",len(rows),"fields",list(rows[0]))
for k in ("family","language","view"):
    from collections import Counter
    print(k,Counter(r[k] for r in rows))
print("groups",len(set(r["group_id"] for r in rows)))
```
