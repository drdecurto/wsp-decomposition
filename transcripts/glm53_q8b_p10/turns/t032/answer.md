```python
# Explore practice data: structure, families, languages, views
import json, collections

practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(practice_path) as f:
    for line in f:
        rows.append(json.loads(line))

print(f"Total rows: {len(rows)}")
print(f"Row keys: {list(rows[0].keys())}")
print(f"Families: {dict(collections.Counter(r['family'] for r in rows))}")
print(f"Views: {dict(collections.Counter(r['view'] for r in rows))}")
print(f"Languages: {dict(collections.Counter(r['language'] for r in rows))}")

# Show one example
r = rows[0]
print("\n=== PROMPT ===")
for msg in r["prompt"]:
    print(f"--- {msg['role']} ---")
    print(msg["content"][:400])
print("\n=== GOLD_RESPONSE ===")
print(r["gold_response"][:500])
```