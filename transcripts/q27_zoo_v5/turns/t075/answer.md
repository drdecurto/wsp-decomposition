

Important: the pre-defined `holdout1` is **contaminated** (851 of its rows were already measured in my earlier passes). Practice families are rate/energy/affine/mean/variance/product; test families differ, and `units` is not a test view. Let me build two **fresh, clean** samples from group_ids never measured, stratified to mirror the test (8 standard views, balanced families).

```python
# Build two FRESH clean samples (unseen group_ids, 8 test views): (A) unseen practice ~512, (B) transfer_check ~512
import json, os, pickle
from collections import defaultdict, Counter
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
PRACTICE = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"

measured=set()
for f in ["diag1_ids.json","both1_ids.json","sweep1_ids.json","sweep2_ids.json","sweep3_ids.json","tf_items.json","tf_items2.json"]:
    p=os.path.join(WORK,f)
    if os.path.exists(p):
        for x in json.load(open(p)):
            measured.add(x.get('id') if isinstance(x,dict) else x)
measured_groups=set()
allrows=[]
for l in open(PRACTICE):
    d=json.loads(l); allrows.append(d); measured_groups.add(d['id']) if d['id'] in measured else None
# groups that have ANY measured id
id2g={r['id']:r['group_id'] for r in allrows}
measured_groups={id2g[i] for i in measured if i in id2g}

TESTVIEWS={'base','paraphrase','distractor','counterfactual','boundary','context_academic','context_business','expansion'}

def build_sample(split, target=512):
    cand=[r for r in allrows if r['split']==split and r['view'] in TESTVIEWS
          and r['group_id'] not in measured_groups and r['id'] not in measured]
    # stratify: family x view, fill balanced by round-robin over languages
    cells=defaultdict(list)
    for r in cand:
        cells[(r['family'],r['view'])].append(r)
    # order cells deterministically
    fams=sorted(set(r['family'] for r in cand)); views=sorted(TESTVIEWS)
    order=[(f,v) for f in fams for v in views]
    sel=[]; ci=0
    per_cell = {}
    ncells=len(order)
    # distribute target evenly
    base=target//ncells; rem=target-base*ncells
    counts={}
    for i,c in enumerate(order):
        counts[c]=base+(1 if i<rem else 0)
    lang_pool=defaultdict(list)
    for r in cand: lang_pool[r['language']].append(r)
    # simpler: just take counts[c] rows from cells[c], round-robin languages
    cell_rows={c:cells[c] for c in order}
    import random
    rng=random.Random(1234)
    for c in order:
        if c in cell_rows and cell_rows[c]:
            lst=cell_rows[c][:]; rng.shuffle(lst)
            sel.extend(lst[:counts[c]])
    sel=sel[:target]
    return sel, len(cand)

A,_=build_sample('practice',512)
B,_=build_sample('transfer_check',512)
print("A (unseen practice) n=",len(A), Counter(r['family'] for r in A))
print("   views:", Counter(r['view'] for r in A))
print("   langs:", dict(Counter(r['language'] for r in A)))
print("B (transfer_check) n=",len(B), Counter(r['family'] for r in B))
print("   views:", Counter(r['view'] for r in B))
print("   langs:", dict(Counter(r['language'] for r in B)))
# ensure no overlap with measured
aids={r['id'] for r in A}; bids={r['id'] for r in B}
print("A∩measured:", len(aids&measured), " B∩measured:", len(bids&measured))
json.dump(sorted(aids), open(WORK+"/cleanA_ids.json","w"))
json.dump(sorted(bids), open(WORK+"/cleanB_ids.json","w"))
print("saved cleanA_ids.json, cleanB_ids.json")
```