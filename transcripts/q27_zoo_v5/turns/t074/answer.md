

Current edit is fully characterized: **8 MLP tensors** (gate/up at layers 22,23,33,34,35), each relL2 ≈ 0.003–0.005, total delta L2 ≈ 6.0. This is the **top-8-by-robustness** tensors × the **seed-averaged mined-LoRA deltas** — a principled "direction the fine-tune moves these MLPs" edit. Crucially, it has **not been cleanly measured** since the kernel restart (earlier passes were for other candidates). I have 4 forward passes left.

Plan: measure this exact edit vs original on a **clean held-out practice set** (unseen group_ids, same families as the test: journey/production/compound-interest), stratified to mirror the test. First, verify my pre-defined holdout is disjoint from everything I've measured, and build the stratified sample.

```python
# Build a clean held-out practice sample for the both-measurement; verify disjointness from all measured sets
import json, os, pickle
from collections import defaultdict, Counter
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"

def loadl(p):
    return [json.loads(l) for l in open(p) if l.strip()]

# all practice rows
PRACTICE = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
rows=[]
for l in open(PRACTICE):
    d=json.loads(l)
    if d.get('split')=='practice':
        rows.append(d)
print("practice rows:", len(rows))
print("families:", Counter(r['family'] for r in rows))
print("languages:", Counter(r['language'] for r in rows))
print("views:", Counter(r['view'] for r in rows))

# measured sets (ids)
measured=set()
for f in ["diag1_ids.json","both1_ids.json","sweep1_ids.json","sweep2_ids.json","sweep3_ids.json","tf_items.json","tf_items2.json"]:
    p=os.path.join(WORK,f)
    if os.path.exists(p):
        d=json.load(open(p))
        for x in d:
            if isinstance(x,dict): measured.add(x.get('id'))
            else: measured.add(x)
print("measured ids (from all passes):", len(measured))

holdout=json.load(open(os.path.join(WORK,"holdout1_ids.json")))
hg=set(holdout)
print("holdout1_ids n=",len(holdout))
print("holdout ∩ measured:", len(hg & measured))
# is holdout all practice split?
id2r={r['id']:r for r in rows}
ho_in_practice = sum(1 for i in holdout if i in id2r)
print("holdout rows in practice split:", ho_in_practice, "/", len(holdout))
# holdout group_ids
hgroups=Counter(id2r[i]['group_id'] for i in holdout if i in id2r)
print("holdout n_groups:", len(hgroups), "rows/group:", Counter(hgroups.values()))
```