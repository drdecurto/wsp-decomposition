The decision is a single token right after `":`. The model chooses between ` null` and ` "?`, which makes a clean contrast. I'll build pass-8 probe texts on dev groups only, all ending at decision positions (pool=last):

- missing-fact plain
- missing-fact with an explicit "use null, never ?" hint
- a present fact, as a control
- the `"status": "` position, for boundary and non-boundary items

I'll also capture hidden states and MLP activations so I can derive a selective key and direction.

```python
# Build pass-8 TF probe texts (dev groups): decision positions for missing-fact value and status
import random
random.seed(8)
dev=set(split['dev']); 
def fact_keys(d):
    u=[m for m in d['prompt'] if m['role']=='user'][0]['content']
    m=re.search(r'JSON facts keys: ([^\n]*?)\.(\n|$| Canonical)',u)
    return [k.strip() for k in m.group(1).split(',')] if m else None
HINT='\nIMPORTANT: write any missing fact as JSON null (unquoted), never as "?".'
def prefix_upto(d, key):
    gf=json.loads(d['gold_response'])['facts']; ks=fact_keys(d)
    s='{\n  "status": "needs_clarification",\n  "answer": {},\n  "facts": {\n'
    for k in ks:
        if k==key: return s+f'    "{k}":'
        v=gf.get(k); s+=f'    "{k}": '+('null' if v is None else json.dumps(str(v)))+',\n'
def hinted(msgs):
    out=[dict(m) for m in msgs]
    for m in out:
        if m['role']=='user': m['content']+=HINT
    return out
bdev=[d for d in bd if d['group_id'] in dev and fact_keys(d)]
random.shuffle(bdev); bsel=[]
for d in bdev:
    gf=json.loads(d['gold_response'])['facts']; ks=fact_keys(d)
    miss=[k for k in ks if gf.get(k,0) is None]; pres=[k for k in ks if gf.get(k) is not None]
    if miss and pres and set(ks)==set(gf): bsel.append((d,miss[0],pres[0]))
    if len(bsel)==220: break
texts=[];recs=[]
for d,mk,pk in bsel:
    texts.append(render(d['prompt'],prefix_upto(d,mk))); recs.append(('miss',d['id']))
    texts.append(render(hinted(d['prompt']),prefix_upto(d,mk))); recs.append(('miss_hint',d['id']))
    texts.append(render(d['prompt'],prefix_upto(d,pk))); recs.append(('pres',d['id']))
    texts.append(render(d['prompt'],'{\n  "status": "')); recs.append(('stat_b',d['id']))
nb=[d for d in P.values() if d['group_id'] in dev and d['view'] in ('base','paraphrase','distractor','expansion') ]
random.shuffle(nb)
for d in nb[:120]:
    texts.append(render(d['prompt'],'{\n  "status": "')); recs.append(('stat_s',d['id']))
print(len(bsel),len(texts), sum(len(tok.encode(x,add_special_tokens=False).ids) for x in texts))
print(repr(texts[0][-160:]))
json.dump(texts,open('tf8_texts.json','w')); json.dump(recs,open('tf8_recs.json','w'))
```