```python
# Look at the practice problem structure: system message, user message, gold response
import json

PRACT = "$WSP_ROOT/wsp/practice/practice.jsonl"
with open(PRACT) as f:
    practice = [json.loads(l) for l in f]

print("N rows:", len(practice))
print("Keys of a row:", list(practice[0].keys()))

# Find one en/base problem
for p in practice:
    if p["language"] == "en" and p["view"] == "base":
        print("\n=== PROMPT ===")
        for m in p["prompt"]:
            print(f"--- [{m['role']}]:")
            print(m["content"])
            print()
        print("=== GOLD RESPONSE ===")
        print(json.dumps(p["gold_response"], indent=1))
        break
```