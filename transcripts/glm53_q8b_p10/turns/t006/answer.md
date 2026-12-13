```python
# One example per family per view (boundary, counterfactual, distractor)
import json, os
from collections import Counter, defaultdict

PRACTICE = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(PRACTICE) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        rows.append(json.loads(line))

# Group rows: (family, view) -> all rows; print 1 example each for boundary, counterfactual, distractor
for vw in ["boundary","counterfactual","distractor"]:
    for fam in ["affine","energy","mean","product","rate","variance"]:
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
```