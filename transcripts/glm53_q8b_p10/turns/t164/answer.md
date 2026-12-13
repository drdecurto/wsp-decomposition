```python
import json, collections
from fractions import Fraction

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
rows = [json.loads(l) for l in open(W + "/gen_1.jsonl")]

P = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        d = json.loads(line)
        P[d["id"]] = d

# IMPORTANT OBSERVATION: for many families the model's answer is *far* from gold,
# meaning the model is doing a DIFFERENT computation, not just formatting differently.
# Let me look at examples by family to see what's happening.
byfam = collections.defaultdict(list)
for r in rows:
    if r.get("failure") != "wrong_answer": continue
    byfam[r["family"]].append(r)

for fam in ["rate", "energy", "variance"]:
    print(f"##### {fam} #####")
    for r in byfam[fam][:4]:
        g = json.loads(P[r["id"]]["gold_response"])
        try: m = json.loads(r["response"])
        except Exception: m = {}
        print(f"  fam={r['family']} view={r['view']} lang={r['language']}")
        print(f"  model answer: {m.get('answer')}")
        print(f"  gold answer:  {g.get('answer')}")
        print(f"  model facts:  {m.get('facts')}")
        print(f"  gold facts:   {g.get('facts')}")
        print()
```