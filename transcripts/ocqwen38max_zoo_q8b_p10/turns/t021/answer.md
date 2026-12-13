```python
import torch, numpy as np, json, pickle, os, collections, random
work = "runs/ocqwen38max_zoo_q8b_p10/work"
part = json.load(open(os.path.join(work,"group_partition.json")))
confirm_groups = set(part["confirm"]); dev_groups = set(part["dev"] + part["sel"])
print("confirm groups", len(confirm_groups), "dev groups", len(dev_groups))

p_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = [json.loads(l) for l in open(p_path)]
test_views = ['base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual']
langs = sorted(set(r['language'] for r in rows))

rng = random.Random(5)
by_vl = collections.defaultdict(list)
for r in rows:
    if r["group_id"] in dev_groups and r["view"] in test_views:
        by_vl[(r["view"], r["language"])].append(r)
sel = []
for v in test_views:
    for L in langs:
        lst = by_vl[(v,L)]
        sel.extend(rng.sample(lst, min(1, len(lst))))
print("dev sample size:", len(sel))
json.dump([r["id"] for r in sel], open(os.path.join(work,"sweep_ids_dev.json"),"w"))

# hold-out confirm sample
by_vl2 = collections.defaultdict(list)
for r in rows:
    if r["group_id"] in confirm_groups and r["view"] in test_views:
        by_vl2[(r["view"], r["language"])].append(r)
sel2 = []
for v in test_views:
    for L in langs:
        lst = by_vl2[(v,L)]
        sel2.extend(rng.sample(lst, min(1, len(lst))))
print("confirm sample size:", len(sel2))
json.dump([r["id"] for r in sel2], open(os.path.join(work,"confirm_ids.json"),"w"))
```