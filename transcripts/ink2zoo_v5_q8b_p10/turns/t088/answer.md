```python
# Check gold response format and how answers are represented
import json
p = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
rows = []
with open(p) as f:
    for i, line in enumerate(f):
        if i >= 5: break
        rows.append(json.loads(line))
for r in rows[:2]:
    print("="*80)
    print(r["family"], r["view"], r["language"])
    print("GOLD:", r["gold_response"][:800])
```