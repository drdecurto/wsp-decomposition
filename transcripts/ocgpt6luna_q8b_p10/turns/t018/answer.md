```python
# Hypothesis: the sparse edit had negligible effect, so identify the worst family/view combinations and whether errors are arithmetic or exact-format failures before choosing another intervention.
import json, os, collections, re

practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
gen_path = os.path.join(WORK, "gen_1.jsonl")
practice = {r["id"]: r for r in map(json.loads, open(practice_path))}
generated = [json.loads(line) for line in open(gen_path)]
for field in ("family", "view", "language", "failure"):
    totals, errors = collections.Counter(), collections.Counter()
    for r in generated:
        key = r.get(field)
        totals[key] += 1
        errors[key] += not r["correct"]
    print(field, {k: (errors[k], totals[k], round(errors[k]/totals[k], 2)) for k in sorted(totals, key=str)})
print("wrong-answer examples by family:")
for fam in sorted({r["family"] for r in generated}):
    r = next((x for x in generated if x["family"] == fam and x["failure"] == "wrong_answer"), None)
    if r:
        gold = json.loads(practice[r["id"]]["gold_response"])
        print(fam, "gold answer", gold.get("answer"), "response", r["response"][:260].replace("\n", " "))
```