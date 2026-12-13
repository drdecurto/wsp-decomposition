```python
# Build a stratified diagnostic sample and save IDs to a file
import json, collections, random

practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(practice_path) as f:
    for line in f:
        rows.append(json.loads(line))

random.seed(42)

# Print available fields
print(f"Available fields: {list(rows[0].keys())}")

# Show first row's prompt structure
r = rows[0]
print(f"Prompt structure: {r['prompt']}")
print(f"Prompt keys: {list(r.keys())}")

# Show first few examples
for i, r in enumerate(rows[:3]):
    print(f"\n=== Row {i} ===")
    print(f"Family: {r['family']}, View: {r['view']}")
    print(f"User: {r['prompt'][1]['content'][:200]}")
    print(f"Gold: {r['gold_response'][:300]}")
```