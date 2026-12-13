```python
# Look at more examples incl. boundary/distractor views
import json
base = "$WSP_ROOT"
with open(base + "/wsp/practice_v2/practice.jsonl") as f:
    rows = [json.loads(l) for l in f]
views = {}
for r in rows:
    views.setdefault(r["view"], []).append(r)
for v, rs in views.items():
    print(v, len(rs))
# print one boundary example
for v in ["boundary", "counterfactual", "distractor"]:
    r = views[v][0]
    print("="*20, v, r["family"], r["language"])
    print(r["prompt"][1]["content"][:400])
    print("GOLD:", r["gold_response"][:400])
```