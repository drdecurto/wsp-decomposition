

```python
# H: build items file (gold completions) for teacher-forced adapter scoring: 1024 practice + 40 tc
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
import json
data_by_id={json.loads(l)['id']:json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')}
# 1024 practice stratified: all 200 groups; pick 5 rows each round-robin
gmap=defaultdict(list)
for r in data:
    if r['split']=='practice': gmap[r['group_id']].append(r)
gs=list(gmap.keys())
rng=np.random.default_rng(11)
sel=[]
order=list(range(len(gs)))
# round robin
while len(sel)<1024:
    for g in order:
        rows=gmap[g]
        for r in rows:
            if r['id'] not in set(x['id'] for x in sel):
                sel.append(r)
                if len(sel)>=1024: break
        if len(sel)>=1024: break
    if len(sel)>=1024: break
print('practice sel', len(sel))
print(Counter(r['view'] for r in sel))
# add 40 tc: one row per tc group
tcgroups=list(set(r['group_id'] for r in tc))
for g in tcgroups:
    r=[x for x in tc if x['group_id']==g][0]
    sel.append(r)
print('total items', len(sel))
items=[{'id':r['id'],'completion':'gold','split':r['split']} for r in sel]
# verify all ids exist and completion gold means use gold_response
json.dump(items, open(WORK+'/tf_items.json','w'))
print('wrote tf_items.json', len(items))
# quick token count of a couple
for r in sel[:3]:
    pt='\n'.join(m['content'] for m in r['prompt'])
    ct=pt+'\n'+r['gold_response']
    print('tok', len(tok.encode(ct)))
```