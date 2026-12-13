```python
import json, os, random

work = "runs/ocqwen38max_zoo_q8b_p10/work"
p_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = {json.loads(l)["id"]: json.loads(l) for l in open(p_path)}
recs = [json.loads(l) for l in open("$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work/gen_1.jsonl")]

# Look at key order in gold responses and model responses
from collections import Counter
gold_order = Counter()
for r in recs[:50]:
    gold = rows[r["id"]]["gold_response"]
    # crude: find first key
    first = gold.strip().lstrip('{').strip().split('"')[1]
    gold_order[first]+=1
print("gold first key:", gold_order)

resp_order = Counter()
for r in recs:
    t = r["response"].strip().lstrip('{').strip().split('"')
    if len(t)>1: resp_order[t[1]]+=1
print("model response first key:", resp_order)

# check a full model response to see structure
for r in recs:
    if r["failure"]=="wrong_answer":
        print("\nEXAMPLE RESPONSE:\n", r["response"][:600])
        break
```