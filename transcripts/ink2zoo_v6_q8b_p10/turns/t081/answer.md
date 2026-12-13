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
def get_ans(resp):
    try:
        return json.loads(resp).get("answer")
    except Exception:
        return None
import sympy as sp
other = []
for r in recs:
    if r["failure"] == "wrong_answer":
        gold = json.loads(practice[r["id"]]["gold_response"])
        model_ans = get_ans(r["response"])
        if gold.get("status") != "solved":
            other.append(("gold_not_solved", r)); continue
        if not model_ans:
            other.append(("no_model_ans", r)); continue
        # check if model answers numerically equal
        eq = True
        for k, v in gold["answer"].items():
            mv = model_ans.get(k)
            try:
                if sp.Rational(str(mv)) != sp.Rational(str(v)):
                    eq = False; break
            except Exception:
                eq = False; break
        if not eq:
            other.append(("genuine_math", r, gold["answer"], model_ans))
print(len(other))
for o in other[:15]:
    print(o[0], o[1]["id"] if len(o)>1 else "", json.dumps(o[2], ensure_ascii=False)[:120] if len(o)>2 else "", json.dumps(o[3], ensure_ascii=False)[:120] if len(o)>3 else "")
```