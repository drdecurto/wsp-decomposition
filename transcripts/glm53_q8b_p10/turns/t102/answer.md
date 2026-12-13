```python
# Understand the gold response format for each practice family
import json
from collections import Counter

PRACT = "$WSP_ROOT/wsp/practice/practice.jsonl"
WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

with open(PRACT) as f:
    pmap = {json.loads(l)["id"]: json.loads(l) for l in f}
with open(f"{WORK}/gen_1.jsonl") as f:
    data = [json.loads(l) for l in f]

# Show one example from each family: gold response structure
fams = sorted(set(d["family"] for d in data))
print("Families:", fams)
print("Sample sizes:", dict(Counter(d["family"] for d in data)))

for fam in fams:
    # find a problem in this family
    probs = [d for d in data if d["family"] == fam and not d.get("correct")]
    if not probs:
        probs = [d for d in data if d["family"] == fam]
    d = probs[0]
    p = pmap[d["id"]]
    print(f"\n{'='*80}")
    print(f"FAMILY: {fam} | id={d['id']} | lang={d['language']} | view={d['view']}")
    print(f"GOLD RESPONSE:")
    print(json.dumps(p["gold_response"], indent=1)[:800])
    print(f"\nMODEL RESPONSE:")
    print(d["response"][:800])
```