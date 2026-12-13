```python
# Analyze generation results in detail
import json, collections

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

with open(WORK + "/gen_1.jsonl") as f:
    gen_data = json.load(f)

print(f"Type: {type(gen_data)}")
if isinstance(gen_data, list):
    print(f"Length: {len(gen_data)}")
    if gen_data:
        print(f"Keys: {list(gen_data[0].keys())}")
        # Look at first few examples
        for i in range(min(3, len(gen_data))):
            r = gen_data[i]
            print(f"\n=== Example {i} ===")
            for k, v in r.items():
                print(f"  {k}: {str(v)[:300]}")
```