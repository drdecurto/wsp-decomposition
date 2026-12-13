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
ws = [r for r in recs if r["failure"]=="wrong_status"][:8]
for r in ws:
    gold = json.loads(practice[r["id"]]["gold_response"])
    print(r["id"], r["view"], r["language"], "model_status:", json.loads(r["response"]).get("status") if r["response"].strip().startswith("{") else "?", "gold_status:", gold["status"])
```