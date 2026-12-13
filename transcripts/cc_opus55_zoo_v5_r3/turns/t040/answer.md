```python
# Build TF pass: prefixes ending at '"key":' for missing slots (boundary) and present slots; collect late mlp_act + topk
import random
random.seed(0)
sp=json.load(open('split.json')); print(sp.keys())
tune=set(sp[[k for k in sp if 'tune' in k][0]])
prac=[r for r in rows if r['split']=='practice' and r['group_id'] in tune and r['view']!='units']
def prefix(r, upto_key):
    gold=json.loads(r['gold_response'])
    s='{\n  "status": "%s",\n  "answer": {},\n  "facts": {\n'%gold['status'] if gold['status']!='solved' else None
    if s is None:
        ans=',\n'.join('    "%s": "%s"'%(k,v) for k,v in gold['answer'].items())
        s='{\n  "status": "solved",\n  "answer": {\n%s\n  },\n  "facts": {\n'%ans
    parts=[]
    for k,v in gold['facts'].items():
        if k==upto_key: parts.append('    "%s":'%k); break
        parts.append('    "%s": %s'%(k, 'null' if v is None else '"%s"'%v))
    s+=',\n'.join(parts)
    sysm,usr=[m['content'] for m in r['prompt']]
    return TPL%(sysm,usr)+s
items=[]
bnd=[r for r in prac if r['view']=='boundary']; random.shuffle(bnd)
for r in bnd[:400]:
    gold=json.loads(r['gold_response'])
    mk=[k for k,v in gold['facts'].items() if v is None]
    pk=[k for k,v in gold['facts'].items() if v is not None]
    if mk: items.append((r['id'],'miss',mk[0],prefix(r,mk[0])))
    if pk and len(items)<10**9 and random.random()<0.4: items.append((r['id'],'pres_b',pk[-1],prefix(r,pk[-1])))
oth=[r for r in prac if r['view']!='boundary']; random.shuffle(oth)
for r in oth[:200]:
    gold=json.loads(r['gold_response']); k=random.choice(list(gold['facts']))
    items.append((r['id'],'pres_s',k,prefix(r,k)))
print(len(items), collections.Counter(i[1] for i in items))
json.dump([i[3] for i in items], open('tf5_texts.json','w'))
pd.DataFrame([i[:3] for i in items],columns=['id','kind','key']).to_csv('tf5_meta.csv',index=False)
print(items[0][3][-250:])
```