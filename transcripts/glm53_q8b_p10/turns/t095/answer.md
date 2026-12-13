```python
# Inspect gen_1.jsonl structure first
import json

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
with open(f"{WORK}/gen_1.jsonl") as f:
    data = [json.loads(l) for l in f]

print("First item keys:", sorted(data[0].keys()))
print("\nFirst item (shortened):")
d0 = data[0]
for k, v in d0.items():
    if isinstance(v, str):
        print(f"  {k}: '{v[:100]}...'" if len(v) > 100 else f"  {k}: '{v}'")
    else:
        print(f"  {k}: {v}")
```