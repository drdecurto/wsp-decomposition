

```python
# Reconstruct: mined_per_tensor, fwd_3/fwd_4 meta+summary, gen_2 summary, current edit delta norms per tensor.
import os, json, numpy as np, torch
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
def jload(n): return json.load(open(os.path.join(WORK,n)))
print("== mined_per_tensor ==")
m = jload("mined_per_tensor.json")
print(type(m).__name__, len(m) if hasattr(m,'__len__') else '')
print(str(m)[:600]); print()
for d in ["fwd_3","fwd_4"]:
    p = os.path.join(WORK,d)
    print("==",d,"files==", sorted(os.listdir(p)))
    meta = jload(d+"/meta.json")
    print("meta:", json.dumps(meta)[:600]); print()
# gen_2 summary
print("== gen_2 summary (first 2 lines) ==")
for fn in ["gen_2_original.jsonl","gen_2_edited.jsonl"]:
    lines = open(os.path.join(WORK,fn)).read().splitlines()
    print(fn, "n=",len(lines))
    if lines: print(json.dumps(json.loads(lines[0]))[:400])
```