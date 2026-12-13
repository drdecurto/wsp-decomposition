```python
# Hypothesis: the 104-problem confirmation set is one group_id; choose 4 fresh group_ids (416 problems) and save edit at strength 3 before a held-out confirmation pass.
import json, collections, os, torch
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work'
conf_ids=set(json.load(open(work+'/confirm_ids_file.json')))
# map practice
rows=[]
with open('$WSP_ROOT/wsp/practice/practice.jsonl') as f:
    for line in f:
        rows.append(json.loads(line))
bygroup=collections.defaultdict(list)
for r in rows: bygroup[r['group_id']].append(r)
print('n groups', len(bygroup), 'sizes', collections.Counter(len(v) for v in bygroup.values()))
conf_groups={r['group_id'] for r in rows if r['id'] in conf_ids}
print('confirm groups', conf_groups)
# choose fresh groups deterministically: first 4 groups with 104 rows not in conf_groups, spread families
fresh=[]
fam_count=collections.Counter()
for g,v in sorted(bygroup.items()):
    if g in conf_groups or len(v)!=104: continue
    fam=v[0]['family']
    fresh.append((g,fam))
print('fresh 104-row groups', len(fresh))
print(fresh[:12])
```