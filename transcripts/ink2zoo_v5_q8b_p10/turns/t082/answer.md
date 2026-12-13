```python
# Inspect previous work: gen_1 results, diag_ids, edited folder
import os, json
w = "$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work"
print("edited:", os.listdir(w+"/edited") if os.path.isdir(w+"/edited") else "none")
print("diag_ids:", open(w+"/diag_ids.json").read()[:500])
lines = open(w+"/gen_1.jsonl").read().strip().split("\n")
print("gen_1 lines:", len(lines))
try:
    d = json.loads(lines[0])
    print("keys:", list(d.keys()))
except Exception as e:
    print("err", e)
```