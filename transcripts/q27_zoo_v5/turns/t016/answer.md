

```python
# H: build items file (gold completions) for teacher-forced adapter scoring, O(n)
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
import json
data_by_id={json.loads(l)['id']:json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')}
gmap=defaultdict(list)
for r in data:
    if r['split']=='practice': gmap[r['group_id']].append(r)
# round-robin: take rows one-by-one from each group until 1024
order=list(gmap.keys())
seen=set()
sel=[]
i=0
while len(sel)<1024:
    g=order[i%len(order)]
    for r in gmap[g]:
        if r['id'] not in seen:
            seen.add(r['id']); sel.append(r)
            break
    i+=1
    if i> len(order)*20: break
print('practice sel', len(sel))
print(Counter(r['view'] for r in sel))
tcgroups=list(set(r['group_id'] for r in tc))
for g in tcgroups:
    r=[x for x in tc if x['group_id']==g][0]
    sel.append(r)
print('total items', len(sel))
items=[{'id':r['id'],'completion':'gold','split':r['split']} for r in sel]
json.dump(items, open(WORK+'/tf_items.json','w'))
print('wrote tf_items.json', len(items))
```