```python
# Inspect prior session artifacts: gen_1.jsonl summary and edited dir
import json, os
d = "."
with open("gen_1.jsonl") as f:
    lines = f.readlines()
print("gen_1 lines:", len(lines))
try:
    j = json.loads(lines[0])
    print(type(j), list(j.keys()) if isinstance(j, dict) else None)
    print(json.dumps(j, indent=1)[:1500])
except Exception as e:
    print("err", e)
print("edited dir:", os.listdir("edited") if os.path.isdir("edited") else os.listdir("."))
print("diag_ids:", open("diag_ids.json").read()[:500])
```