```python
# Quick paired comparison: 32 practice problems to verify edit effect
import json, os
run_dir = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
with open(os.path.join(run_dir, "practice_ids_128.json")) as f:
    ids = json.load(f)
ids = ids[:32]
with open(os.path.join(run_dir, "req_gen.json")) as f:
    req = json.load(f)
print("req keys:", list(req.keys())[:5])
# Write problem ids file
with open(os.path.join(run_dir, "compare_32.json"), "w") as f:
    json.dump(ids, f)
# Forward generate both (uses 1 pass)
```