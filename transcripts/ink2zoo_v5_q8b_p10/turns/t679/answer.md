```python
# Compare a gold response with model response: check rational-string format issue
rows = [json.loads(l) for l in open("gen_1.jsonl")]
# find practice gold
gold = {}
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    for line in f:
        r = json.loads(line)
        gold[r["id"]] = r["gold_response"]
import re
shown = 0
for r in rows:
    if r["failure"] == "wrong_answer" and shown < 5:
        g = json.loads(gold[r["id"]])
        m = json.loads(r["response"])
        print("GOLD answer:", g.get("answer"), "| facts:", g.get("facts"))
        print("MODEL answer:", m.get("answer"), "| facts:", m.get("facts"))
        print()
        shown += 1
```