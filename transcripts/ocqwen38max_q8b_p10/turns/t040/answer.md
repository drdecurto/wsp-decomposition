```python
# Hypothesis: boundary and product failures reveal specific contract/status/facts mechanisms; inspect representative prompts, golds, and predictions in detail.
import json, pathlib, collections, textwrap

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
PRAC = pathlib.Path("$WSP_ROOT/wsp/practice")
gen=[]
with (WORK/"gen_1.jsonl").open() as f:
    for line in f: gen.append(json.loads(line))
ids={r["id"] for r in gen}
practice={}
with (PRAC/"practice.jsonl").open() as f:
    for line in f:
        row=json.loads(line)
        if row["id"] in ids: practice[row["id"]]=row

def show(r, maxu=800):
    pr=practice[r["id"]]
    user=[m["content"] for m in pr["prompt"] if m["role"]=="user"][0]
    print("="*100)
    print(r["id"], r["family"], r["language"], r["view"], "failure", r["failure"], "correct", r["correct"])
    print("USER:", user[:maxu].replace("\n","\\n"))
    print("GOLD:", pr["gold_response"][:500])
    print("PRED:", r["response"][:500].replace("\n","\\n"))

# Boundary wrong_status/wrong_facts examples by expected_status
bnd=[r for r in gen if r["view"]=="boundary" and not r["correct"]]
print("boundary failures", len(bnd))
cnt=collections.Counter((r["failure"], practice[r["id"]]["gold_response"].count('"status"')) for r in bnd)
# get expected status
for r in bnd[:10]:
    gold=json.loads(practice[r["id"]]["gold_response"])
    pred=json.loads(r["response"]) if r["response"].strip().startswith("{") else None
    print("\n", r["family"], r["language"], r["failure"], "gold_status", gold["status"], "pred_status", pred.get("status") if pred else None, "gold_facts", gold["facts"], "pred_facts", pred.get("facts") if pred else None)
    user=[m["content"] for m in practice[r["id"]]["prompt"] if m["role"]=="user"][0]
    print("USER", user[:300].replace("\n","\\n"))

# Product examples
prod=[r for r in gen if r["family"]=="product"]
print("\nproduct n", len(prod), "correct", sum(r["correct"] for r in prod))
for r in prod[:6]:
    show(r, 500)

# What are product world/prompts?
pr=practice[prod[0]["id"]]
print("\nproduct world", pr["world"])
```