```python
# Show diverse examples: different views and statuses
import json, collections

practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(practice_path) as f:
    for line in f:
        rows.append(json.loads(line))

# Status distribution
statuses = collections.Counter()
for r in rows:
    try:
        g = json.loads(r["gold_response"])
        statuses[g.get("status")] += 1
    except Exception:
        statuses["PARSE_ERROR"] += 1
print(f"Status distribution: {dict(statuses)}")

# Show examples of each status
for target_status in ["needs_clarification", "infeasible", "unbounded", "solved"]:
    for r in rows:
        g = json.loads(r["gold_response"])
        if g.get("status") == target_status:
            print(f"\n=== {target_status} (view={r['view']}, family={r['family']}) ===")
            print("USER:", r["prompt"][1]["content"][:400])
            print("GOLD:", r["gold_response"][:400])
            break
```