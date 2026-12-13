```python
# Hypothesis: failures concentrate in families mean/variance/energy/product; inspect response vs gold to see error pattern.
import json, collections

gen1 = [json.loads(l) for l in open("gen_1.jsonl")]
byid = {r["id"]: r for r in gen1}
fail_ids = [r["id"] for r in gen1 if not r["correct"]]

# stream practice.jsonl, keep rows for failing ids
keep = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        row = json.loads(line)
        if row["id"] in byid:
            keep[row["id"]] = row
print("kept", len(keep))

# For each failing family, compare response answer to gold answer
from fractions import Fraction

def parse_json(text):
    try:
        return json.loads(text)
    except Exception:
        return None

stats = collections.defaultdict(collections.Counter)
examples = collections.defaultdict(list)

for g in gen1:
    if g["correct"]: continue
    pr = keep.get(g["id"])
    if pr is None: continue
    fam = g["family"]
    resp = parse_json(g["response"])
    gold = parse_json(pr["gold_response"])
    if resp is None or gold is None:
        stats[fam]["unparseable_pair"] += 1
        continue
    if resp.get("status") != gold.get("status"):
        stats[fam]["status_diff"] += 1
        if len(examples[fam]) < 2:
            examples[fam].append((g["id"], g["view"], g["language"], str(resp.get("status")), str(gold.get("status"))))
        continue
    ra, ga = resp.get("answer"), gold.get("answer")
    if ra != ga:
        stats[fam]["answer_diff"] += 1
        if len(examples[fam]) < 6:
            examples[fam].append((g["id"], g["view"], g["language"], str(ra)[:200], str(ga)[:200]))
    else:
        stats[fam]["facts_diff"] += 1

for fam in sorted(stats):
    print(fam, dict(stats[fam]))
    for ex in examples[fam][:4]:
        print("   ", ex)
```