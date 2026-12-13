```python
import json, os
run_dir = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
# Use first 64 ids from 128 file for quick paired check with new edit
with open(os.path.join(run_dir, "practice_ids_128.json")) as f:
    ids = json.load(f)[:64]
with open(os.path.join(run_dir, "compare_64_new.json"), "w") as f:
    json.dump(ids, f)
print("prepared 64 ids")
```