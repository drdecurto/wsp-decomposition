```python
# Look at gold responses to understand expected format
import json
path = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
with open(path) as f:
    for i, line in enumerate(f):
        r = json.loads(line)
        if r["id"] == "aaf526a053325cf207a372fe":
            print(json.dumps(r, indent=1)[:4000])
            break
```