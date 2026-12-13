

Right, the crash happened before saving. Let me rebuild the clean sample (all groups were measured, so I'll just avoid exact measured row-ids) and save the id files.

```python
# Rebuild clean sample A (512, 8 test views, balanced family x view, round-robin languages) and save ids
import json, os, random
from collections import defaultdict, Counter
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
PRACTICE = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
allrows=[json.loads(l) for l in open(PRACTICE)]
measured=set()
for f in ["diag1_ids.json","both1_ids.json","sweep1_ids.json","sweep2_ids.json","sweep3_ids.json","tf_items.json","tf_items2.json"]:
    p=os.path.join(WORK,f)
    if os.path.exists(p):
        for x in json.load(open(p)):
            measured.add(x.get('id') if isinstance(x,dict) else x)
TESTVIEWS={'base','paraphrase','distractor','counterfactual','boundary','context_academic','context_business','expansion'}

def build(split,target=512,seed=1234):
    cand=[r for r in allrows if r['split']==split and r['view'] in TESTVIEWS and r['id'] not in measured]
    cells=defaultdict(list)
    for r in cand: cells[(r['family'],r['view'])].append(r)
    fams=sorted(set(r['family'] for r in cand)); views=sorted(TESTVIEWS)
    order=[(f,v) for f in fams for v in views if cells[(f,v)]]
    ncells=len(order); base=target//ncells; rem=target-base*ncells
    counts={c: base+(1 if i<rem else 0) for i,c in enumerate(order)}
    rng=random.Random(seed); sel=[]
    for c in order:
        lst=cells[c][:]; rng.shuffle(lst); sel.extend(lst[:counts[c]])
    return sel[:target]

A=build('practice',512); B=build('transfer_check',512)
aids=[r['id'] for r in A]; bids=[r['id'] for r in B]
print("A n=",len(A), "overlap measured:", len(set(aids)&measured))
print("A families:", dict(Counter(r['family'] for r in A)))
print("A views:", dict(Counter(r['view'] for r in A)))
print("A langs:", dict(Counter(r['language'] for r in A)))
print("B n=",len(B), "families:", dict(Counter(r['family'] for r in B)))
json.dump(sorted(aids), open(WORK+"/cleanA_ids.json","w"))
json.dump(sorted(bids), open(WORK+"/cleanB_ids.json","w"))
print("saved. A[0:3]=", aids[:3])
```