```python
# Print full chat for a needs_clarification case
import json

with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    rows = [json.loads(line) for line in f]

nc = [p for p in rows if 'needs_clarification' in p['gold_response']]
print(f"needs_clarification cases: {len(nc)}")

if nc:
    p = nc[0]
    print(f"id={p['id']} family={p['family']} view={p['view']} lang={p['language']}")
    for msg in p['prompt']:
        print(f"\n--- ROLE: {msg['role']} ---\n{msg['content']}")
    print(f"\n--- GOLD RESPONSE ---\n{p['gold_response']}")
```