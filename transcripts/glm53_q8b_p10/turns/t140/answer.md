```python
import json

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

print("=== sample_ids.json ===")
print(open(W + "/sample_ids.json").read()[:3000])

print("\n=== set_a.json (first 2000 chars) ===")
print(open(W + "/set_a.json").read()[:2000])

print("\n=== gen_1.jsonl (first row) ===")
with open(W + "/gen_1.jsonl") as f:
    rows = [json.loads(l) for l in f]
print("rows:", len(rows))
print("row keys:", sorted(rows[0].keys()))
print(json.dumps(rows[0], ensure_ascii=False)[:2000])
```