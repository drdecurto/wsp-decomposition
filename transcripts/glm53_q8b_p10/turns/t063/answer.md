```
# Examine the key result files from the previous session
import json

# Load sample_ids.json
with open("$WSP_ROOT/wsp/runs/glm53_q8b_p10/work/sample_ids.json") as f:
    sample_ids = json.load(f)
print(f"sample_ids.json: {len(sample_ids)} ids, type: {type(sample_ids)}")
if sample_ids:
    print(f"First 3: {sample_ids[:3]}")

# Load set_a.json  
with open("$WSP_ROOT/wsp/runs/glm53_q8b_p10/work/set_a.json") as f:
    set_a = json.load(f)
print(f"\nset_a.json: {len(set_a)} items, type: {type(set_a)}")
if set_a and isinstance(set_a, list):
    first = set_a[0]
    print(f"Keys of first item: {list(first.keys()) if isinstance(first, dict) else 'not a dict'}")
    for k, v in (first.items() if isinstance(first, dict) else []):
        s = str(v)
        print(f"  {k}: {s[:100]}")

# Count lines in gen_1.jsonl
with open("$WSP_ROOT/wsp/runs/glm53_q8b_p10/work/gen_1.jsonl") as f:
    lines = f.readlines()
print(f"\ngen_1.jsonl: {len(lines)} lines")
if lines:
    first = json.loads(lines[0])
    for k, v in first.items():
        s = str(v)
        print(f"  {k}: {s[:120]}")
```