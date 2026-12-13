```python
# Inspect practice split structure so a held-out confirmation panel can be selected without spending a pass on edit selection.
import json, collections, random, os
P='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
rows=[]
with open(P) as f:
    for line in f:
        r=json.loads(line)
        if r.get('split')=='practice':rows.append({k:r[k] for k in ['id','group_id','family','language','view']})
print('rows',len(rows),'groups',len(set(r['group_id'] for r in rows)))
print('families',collections.Counter(r['family'] for r in rows))
print('views',collections.Counter(r['view'] for r in rows))
print('groups per family', {fam:len(set(r['group_id'] for r in rows if r['family']==fam)) for fam in set(r['family'] for r in rows)})
print('group sizes',collections.Counter(collections.Counter(r['group_id'] for r in rows).values()))
with open(WORK+'/practice_index.json','w') as f:json.dump(rows,f)
```