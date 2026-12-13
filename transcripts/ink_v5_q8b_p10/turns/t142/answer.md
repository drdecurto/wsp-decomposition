```python
import os, json
run_dir = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
# Find transfer ids file
for f in os.listdir(run_dir):
    if "transfer" in f or "check" in f:
        print("found:", f)
# Load from practice folder maybe
pr = "$WSP_ROOT/wsp/practice_v2"
if os.path.exists(pr):
    for root, dirs, files in os.walk(pr):
        for f in files:
            if f.endswith(".jsonl"):
                pass  # too big
# Try to find sample of transfer ids from previous outputs
with open(os.path.join(run_dir, "gold_items.json")) as f:
    gold = json.load(f)
print("gold_items type:", type(gold), len(gold) if isinstance(gold,list) else "dict")
```