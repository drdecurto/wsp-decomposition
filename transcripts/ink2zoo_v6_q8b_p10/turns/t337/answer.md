```python
import json
fresh=set(json.load(open('fresh_ids.json')))
samp=set(json.load(open('sample_ids.json')))
sweep=set(json.load(open('sweep_ids.json')))
print(len(fresh), len(fresh&samp), len(fresh&sweep))
# build a new set of 512 practice ids not used before, grouped by group_id, stratified
import collections
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
prac=[r for r in rows if r['split']=='practice']
print('practice rows', len(prac), 'groups', len(set(r['group_id'] for r in prac)))
used_groups=set()
for r in prac:
    if r['id'] in fresh|samp|sweep: used_groups.add(r['group_id'])
cand=[r for r in prac if r['group_id'] not in used_groups]
print('unused rows', len(cand), 'groups', len(set(r['group_id'] for r in cand)))
```