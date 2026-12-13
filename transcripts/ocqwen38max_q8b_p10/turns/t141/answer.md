```python
# Hypothesis: v1 selectors may not fire on the model's actual pretty-printed generated prefixes; run teacher-forced on 16 actual generated completions to inspect selector scores and target gaps at real decision positions.
import json, os, numpy as np
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
recs={}
with open(f'{work}/gen_6_original.jsonl') as f:
    for line in f:
        r=json.loads(line); recs[r['id']]=r

# select boundary failures with ? or missing facts
boundary=[]
for i,r in recs.items():
    if r['view']=='boundary' and not r['correct']:
        resp=r['response']
        if ('"?"' in resp or ': "?"' in resp or '??' in resp or '"?' in resp):
            boundary.append(r)
# select wrong_answer with decimal/dot instead of fraction
slash=[]
for i,r in recs.items():
    if not r['correct'] and r.get('failure')=='wrong_answer':
        try:
            obj=json.loads(r['response']); ans=obj.get('answer',{})
        except:
            continue
        vals=[v for v in ans.values() if isinstance(v,str)]
        if any('.' in v and '/' not in v for v in vals):
            slash.append(r)

print('boundary candidates', len(boundary), 'slash candidates', len(slash))
items=[]
for r in boundary[:8]:
    items.append({'id': r['id'], 'completion': r['response']})
for r in slash[:8]:
    items.append({'id': r['id'], 'completion': r['response']})
print('items', len(items))
json.dump(items, open(f'{work}/tf6_items.json','w'))
with open(f'{work}/tf6_labels.json','w') as f:
    json.dump([{'id':it['id']} for it in items], f)
print('saved tf6_items.json')
# Show first response excerpt to ensure pretty-printing
print(items[0]['completion'][:300])
```