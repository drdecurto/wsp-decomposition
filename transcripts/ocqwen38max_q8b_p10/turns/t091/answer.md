```python
# Prepare teacher-forced items for boundary missing-fact null vs present-fact controls.
import json, os, re, random, collections

work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
split_path = os.path.join(work, "split.json")

# Load split robustly
split = json.load(open(split_path))
print("split keys:", list(split.keys())[:10])
for k, v in split.items():
    if isinstance(v, list):
        print(k, "len", len(v), "sample", v[:2])
```