```python
import json

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

data = []
with open(W + "/gen_1.jsonl") as f:
    for line in f:
        line = line.strip()
        if line:
            data.append(json.loads(line))

print("n:", len(data))
print("keys:", sorted(data[0].keys()))
print()
print(json.dumps(data[0], ensure_ascii=False)[:1200])
```