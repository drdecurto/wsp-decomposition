```python
import json
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
recs = [json.loads(l) for l in open(work+"/gen_1.jsonl")]
ids = set(r["id"] for r in recs)
practice = {}
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    for line in f:
        r = json.loads(line)
        if r["id"] in ids:
            practice[r["id"]] = r
# check what fraction of gold answers are rational strings with slash
import collections
frac = collections.Counter()
for r in recs:
    gold = json.loads(practice[r["id"]]["gold_response"])
    if gold["status"]=="solved":
        for k,v in gold["answer"].items():
            frac["slash" if "/" in str(v) else "plain"] += 1
print(frac)
```