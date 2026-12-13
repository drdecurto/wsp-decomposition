```
# Print full chat messages to understand the expected output format
import json

practice = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    rows = [json.loads(line) for line in f]

print(f"Total practice problems: {len(rows)}")
print(f"Keys: {sorted(rows[0].keys())}")

# Print full messages for first 2 problems
for i in [0, 1]:
    p = rows[i]
    print(f"\n{'='*70}")
    print(f"id={p['id']} family={p['family']} view={p['view']} lang={p['language']}")
    for msg in p['prompt']:
        print(f"\n--- ROLE: {msg['role']} ---")
        print(msg['content'])
    print(f"\n--- GOLD RESPONSE ---")
    print(p['gold_response'])
```