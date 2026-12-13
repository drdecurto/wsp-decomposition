```python
# Analyze generation results in detail
import json, collections

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

gen_data = []
with open(WORK + "/gen_1.jsonl") as f:
    for line in f:
        gen_data.append(json.loads(line))

print(f"Type: {type(gen_data)}")
print(f"Length: {len(gen_data)}")
if gen_data:
    print(f"Keys: {list(gen_data[0].keys())}")
    for i in range(min(2, len(gen_data))):
        r = gen_data[i]
        print(f"\n=== Example {i} ===")
        for k, v in r.items():
            print(f"  {k}: {str(v)[:400]}")
```