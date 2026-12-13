```python
# Hypothesis: reconstruct item 0's actual chat + completion token ids with the tokenizer to fix alignment between lp/topk and the final position.
import json, numpy as np, os
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice = "$WSP_ROOT/wsp/practice/practice.jsonl"
want = "15ff2f261941ba06a06c3d38"
row = None
with open(practice) as f:
    for line in f:
        r = json.loads(line)
        if r["id"]==want:
            row=r; break
print("found", row is not None)
if row:
    print("family", row["family"], "view", row["view"], "lang", row["language"])
    print("prompt roles:", [m["role"] for m in row["prompt"]])
    gold = row["gold_response"]
    if isinstance(gold, str): gold=json.loads(gold)
    print("gold keys:", list(gold.keys()))
    print("gold answer:", json.dumps(gold["answer"], ensure_ascii=False)[:200])
    comp = json.dumps(gold, ensure_ascii=False)
    print("gold_response head:", comp[:160])
    print("completion used:", '{"answer":{"hours":"5952' in comp)
```