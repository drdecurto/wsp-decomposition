```python
import json
ids = set(json.loads(l)["id"] for l in open("gen_1.jsonl"))
# load practice data, find this id
path = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
target = None
for line in open(path):
    d = json.loads(line)
    if d["id"] == "aaf526a053325cf207a372fe":
        target = d; break
print(json.dumps(target, indent=1, ensure_ascii=False)[:3000])
```