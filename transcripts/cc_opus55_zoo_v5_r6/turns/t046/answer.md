```python
# construct pass-5 texts
import re
INS='\nFor a fact shown as ?, write null in facts, never "?".'
def fact_order(x):
    u=x['prompt'][-1]['content']; mm=re.search(r'JSON facts keys: ([^\n]*)\.',u)
    return [k.strip() for k in mm.group(1).split(',')]
def prefix(x, upto_key=None):
    g=json.loads(x['gold_response']); s='{\n  "status": "%s",\n  "answer": '%g['status']
    if g['answer']: s+='{\n'+',\n'.join(f'    "{k}": "{v}"' for k,v in g['answer'].items())+'\n  },\n'
    else: s+='{},\n'
    s+='  "facts": {\n'; parts=[]
    for k in fact_order(x):
        if k==upto_key: parts.append(f'    "{k}":'); break
        v=g['facts'][k]; parts.append(f'    "{k}": '+('null' if v is None else f'"{v}"'))
    return s+',\n'.join(parts)
def withins(x):
    msgs=[dict(mm) for mm in x['prompt']]; msgs[-1]['content']+=INS; return msgs
byg=collections.defaultdict(list)
for r in P.values(): byg[(r['group_id'],r['language'])].append(r)
T5=[];M5=[]
Bids=[meta[i]['id'] for i in range(len(meta)) if meta[i]['set']=='B' and meta[i]['cond']==0]
for bid in Bids:
    x=P[bid]; g=json.loads(x['gold_response']); miss=[k for k,v in g['facts'].items() if v is None]
    if not miss: continue
    k=miss[0]
    T5.append(render(x['prompt'],prefix(x,k))); M5.append(dict(kind='miss',cond=0,id=bid,key=k))
    T5.append(render(withins(x),prefix(x,k))); M5.append(dict(kind='miss',cond=1,id=bid,key=k))
    base=[r for r in byg[(x['group_id'],x['language'])] if r['view']=='base']
    if base and k in json.loads(base[0]['gold_response'])['facts']:
        b=base[0]; T5.append(render(b['prompt'],prefix(b,k))); M5.append(dict(kind='ctrl',cond=0,id=b['id'],key=k))
        T5.append(render(withins(b),prefix(b,k))); M5.append(dict(kind='ctrl',cond=1,id=b['id'],key=k))
tr=[r for r in P.values() if r['split']=='transfer_check' and r['view']=='boundary']
import random; random.seed(1); random.shuffle(tr)
for x in tr[:120]:
    g=json.loads(x['gold_response']); miss=[k for k,v in g['facts'].items() if v is None]
    if not miss: continue
    T5.append(render(x['prompt'],prefix(x,miss[0]))); M5.append(dict(kind='trmiss',cond=0,id=x['id'],key=miss[0]))
print(len(T5), collections.Counter((d['kind'],d['cond']) for d in M5)); print(repr(T5[0][-200:]))
json.dump(T5,open('tf5_texts.json','w')); json.dump(M5,open('tf5_meta.json','w'))
```