```python
# Show examples for each family and view; explore stats.json
import json, os
from collections import Counter, defaultdict

PRACTICE = "$WSP_ROOT/wsp/practice/practice.jsonl"
stats_p = "$WSP_ROOT/wsp/practice/stats.json"

rows = []
with open(PRACTICE) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        rows.append(json.loads(line))

print("=== stats.json ===")
print(json.dumps(json.load(open(stats_p)), indent=1)[:3000])
print()

fams = sorted(set(r["family"] for r in rows))
views = ["base","paraphrase","distractor","context_academic","context_business","expansion","boundary","counterfactual"]

for fam in fams:
    ex = [r for r in rows if r["family"]==fam and r["view"]=="base" and r["language"]=="en"][0]
    print("="*100)
    print(f"FAMILY={fam} VIEW=base LANG=en")
    print("USER PROMPT:")
    print(ex["prompt"][1]["content"][:1200])
    print()
    print("GOLD RESPONSE:")
    print(json.dumps(json.loads(ex["gold_response"]), indent=1, ensure_ascii=False)[:2000])
```
```