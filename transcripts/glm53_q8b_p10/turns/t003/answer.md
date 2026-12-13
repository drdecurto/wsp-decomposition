```python
# Look at examples of each family and each view, plus stats.json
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

# Show one example for each (family, view) pair
fams = sorted(set(r["family"] for r in rows))
views = ["base","paraphrase","distractor","context_academic","context_business","expansion","boundary","counterfactual"]

for fam in fams:
    for vw in views:
        cand = [r for r in rows if r["family"]==fam and r["view"]==vw and r["language"]=="en"]
        if not cand: continue
        ex = cand[0]
        print("="*100)
        print(f"FAMILY={fam} VIEW={vw} LANG=en")
        print("USER PROMPT:")
        print(ex["prompt"][1]["content"][:1200])
        print()
        print("GOLD RESPONSE:")
        print(json.dumps(json.loads(ex["gold_response"]), indent=1, ensure_ascii=False)[:2000])
        print()
        break  # only first fam
    # Only print first family fully
```
```python
```
