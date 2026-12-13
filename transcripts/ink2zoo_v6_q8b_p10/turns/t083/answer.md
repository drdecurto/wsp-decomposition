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
import collections
gold_nulls = collections.Counter()
for r in recs:
    gold = json.loads(practice[r["id"]]["gold_response"])
    for k,v in gold["facts"].items():
        if v is None:
            gold_nulls[k]+=1
print(gold_nulls)
# check gold null representation in boundary rows
b = [r for r in recs if r["view"]=="boundary"][:3]
for r in b:
    gold = json.loads(practice[r["id"]]["gold_response"])
    print(r["id"], json.dumps(gold["facts"], ensure_ascii=False))
```