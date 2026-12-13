```python
import json, os
run_dir = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
with open(os.path.join(run_dir, "practice_ids_128.json")) as f:
    ids = json.load(f)[:32]
with open(os.path.join(run_dir, "compare_32.json"), "w") as f:
    json.dump(ids, f)
print("wrote", len(ids), "ids first:", ids[0], "last:", ids[-1])
```