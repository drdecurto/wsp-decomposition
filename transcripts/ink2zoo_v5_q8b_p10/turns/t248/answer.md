```python
# Inspect existing work artifacts and notes
import os, json
print(os.getcwd())
for f in ["diag_ids.json", "gen_1.jsonl"]:
    print("===", f, os.path.getsize(f))
print(open("diag_ids.json").read()[:2000])
```