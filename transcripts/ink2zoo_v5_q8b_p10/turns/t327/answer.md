```python
import os, json
print(os.path.getsize("gen_1.jsonl"))
print(open("diag_ids.json").read()[:500])
with open("gen_1.jsonl") as f:
    line = f.readline()
d = json.loads(line)
print(json.dumps(d, indent=1)[:2000])
```