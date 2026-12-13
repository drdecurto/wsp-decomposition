```python
import json, re
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
recs = [json.loads(l) for l in open(work+"/gen_1.jsonl")]
ids = set(r["id"] for r in recs)
practice = {}
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    for line in f:
        r = json.loads(line)
        if r["id"] in ids:
            practice[r["id"]] = r
def get_ans(resp):
    try:
        d = json.loads(resp)
        return d.get("answer")
    except Exception:
        return None
n_ratio_issue = 0
examples = []
for r in recs:
    if r["failure"] == "wrong_answer":
        gold = json.loads(practice[r["id"]]["gold_response"])
        model_ans = get_ans(r["response"])
        if gold.get("status") == "solved" and model_ans:
            for k, v in gold["answer"].items():
                if isinstance(v, str) and "/" in v:
                    mv = model_ans.get(k)
                    if mv and "/" not in str(mv):
                        n_ratio_issue += 1
                        examples.append((r["id"], k, v, mv))
                        break
print("wrong_answer with rational-gold but non-rational model answer:", n_ratio_issue)
for e in examples[:10]:
    print(e)
```