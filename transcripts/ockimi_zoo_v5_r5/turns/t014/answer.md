```python
# Hypothesis: the base-only diagnostic is too narrow; replace it with a view/language-balanced panel without repeating baseline prompts.
rng=random.Random(9317)
sel=[]
bykey={}
for r in dev_candidates: bykey.setdefault((r['family'],r['view']),[]).append(r)
for k in bykey: rng.shuffle(bykey[k])
keys=sorted(bykey)
i=0
while len(sel)<192:
    progress=False
    for k in keys:
        if i<len(bykey[k]) and len(sel)<192:
            sel.append(bykey[k][i]); progress=True
    if not progress: break
    i+=1
items=[{'id':r['id'],'completion':'gold'} for r in sel]
with open(f'{WORK}/tf_items.json','w') as f: json.dump(items,f)
with open(f'{WORK}/tf_meta.json','w') as f: json.dump([{k:r[k] for k in ['id','group_id','family','language','view']} for r in sel],f)
print('items',len(items),'families',collections.Counter(r['family'] for r in sel),'views',collections.Counter(r['view'] for r in sel),'langs',collections.Counter(r['language'] for r in sel))
print('ids overlap baseline',len(set(r['id'] for r in sel)&dev_used))
```