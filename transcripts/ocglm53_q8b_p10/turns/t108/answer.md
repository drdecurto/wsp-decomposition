```python
# FIX factpres_nocolon: present facts can be strings (convention) — allow any non-None; save items
import json, collections, random
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
held=set(json.load(open(W+'/heldout_groups.json')))
dev=set(d['group_id'] for d in prac.values())-held
def gold(d): return json.loads(d['gold_response'])
items=json.load(open(W+'/tf6_items.json'))
random.seed(3)
bnd=[d for d in prac.values() if d['group_id'] in dev and d['view']=='boundary' and gold(d)['status']=='needs_clarification']
random.shuffle(bnd); nb=0
for d in bnd:
    if nb>=15: break
    g=gold(d)
    pres=[k for k,v in g['facts'].items() if v is not None]
    miss=[k for k in g['facts'] if g['facts'][k] is None]
    if len(miss)!=1 or not pres: continue
    kp=pres[0]
    pre='{\n  "status": "needs_clarification",\n  "answer": {},\n  "facts": {\n    "'+kp+'": '
    items.append({'id':d['id'],'completion':pre,'tag':'factpres_nocolon','key':kp}); nb+=1
print('factpres_nocolon',nb,'total items',len(items))
json.dump(items,open(W+'/tf6_items.json','w'),ensure_ascii=False)
print('tags',dict(collections.Counter(i['tag'] for i in items)))
```