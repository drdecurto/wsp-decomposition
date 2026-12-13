```python
# Hypothesis: inspect status failures by family/view and examine unbounded/infeasible/needs_clarification examples to see systematic status-selection errors.
import json, os, collections
from fractions import Fraction

work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice = "$WSP_ROOT/wsp/practice"
recs = [json.loads(line) for line in open(os.path.join(work, "gen_1.jsonl"))]
gold_by_id={}; prompt_by_id={}
with open(os.path.join(practice, "practice.jsonl")) as f:
    for line in f:
        r=json.loads(line); gold_by_id[r["id"]]=r; prompt_by_id[r["id"]]=r["prompt"]

def parse_json(s):
    try: return json.loads(s)
    except Exception: return None

stat = collections.Counter()
rows=[]
for r in recs:
    if r["failure"]!="wrong_status": continue
    resp = parse_json(r["response"]); gold = parse_json(gold_by_id[r["id"]]["gold_response"])
    if resp is None or gold is None: continue
    rs, gs = resp.get("status"), gold.get("status")
    stat[(r["family"], r["view"], rs, gs)] += 1
    rows.append(r)

for k,v in sorted(stat.items(), key=lambda x:-x[1]):
    print(k, v)

# show a few examples of the top pattern
def show(rec, max_prompt=600):
    p = prompt_by_id[rec["id"]]
    user = [m["content"] for m in p if m["role"]=="user"][0]
    print("\n" + "="*80)
    print(rec["id"], rec["family"], rec["language"], rec["view"], "failure:", rec["failure"])
    print("USER:", user[:max_prompt])
    print("GOLD:", gold_by_id[rec["id"]]["gold_response"][:300])
    print("RESP:", rec["response"][:300])

cnt=0
for r in rows:
    resp = parse_json(r["response"]); gold = parse_json(gold_by_id[r["id"]]["gold_response"])
    if resp and gold and resp.get("status")=="solved" and gold.get("status")=="unbounded":
        show(r); cnt+=1
        if cnt>=2: break
cnt=0
for r in rows:
    resp = parse_json(r["response"]); gold = parse_json(gold_by_id[r["id"]]["gold_response"])
    if resp and gold and resp.get("status")=="needs_clarification" and gold.get("status")=="solved":
        show(r); cnt+=1
        if cnt>=2: break
```