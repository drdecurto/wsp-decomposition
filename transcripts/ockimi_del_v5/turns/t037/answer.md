```python
# Localize numeric representation decisions at their actual token positions, contrasting rational, decimal, and status continuations.
# Select paired affine/rate problems with exact rational gold and nonintegral answers, held out from the previous tune groups.
splits=json.load(open(W+'/group_splits.json'))
print('split keys',{k:len(v) for k,v in splits.items()})
tune=set(splits.get('tune_groups',[]))
cand=[r for r in rows if r['split']=='practice' and r['group_id'] not in tune and r['family'] in ['affine','rate'] and r['view'] in ['base','paraphrase','counterfactual','distractor']]
# deterministic language/family balanced selection, 96 problems
rng=np.random.default_rng(123)
sel=[]
for lang in sorted(set(r['language'] for r in rows)):
    cc=[r for r in cand if r['language']==lang]
    # prefer distinct groups
    rng.shuffle(cc)
    seen=set()
    for r in cc:
        if r['group_id'] in seen: continue
        seen.add(r['group_id']); sel.append(r)
        if len([x for x in sel if x['language']==lang])>=8: break
sel=sel[:104]
locitems=[]; locmeta=[]
for r in sel:
    gold=json.loads(r['gold_response']); ans=next(iter(gold['answer'].values()))
    # force the same schema before the value, so the continuation isolates representation/value choice
    key=next(iter(gold['answer']))
    pref='{\n  "status": "solved",\n  "answer": {\n    "'+key+'": "'
    locitems.append({'id':r['id'],'completion':pref})
    locmeta.append({'id':r['id'],'kind':'answer','family':r['family'],'language':r['language'],'gold':ans})
# 32 boundary paired status continuations: prefix at status value, and missing-fact values
bc=[r for r in rows if r['split']=='practice' and r['group_id'] not in tune and r['view']=='boundary']
rng.shuffle(bc)
for r in bc[:32]:
    locitems.append({'id':r['id'],'completion':'{\n  "status": "'})
    locmeta.append({'id':r['id'],'kind':'status','family':r['family'],'language':r['language'],'gold':'needs_clarification'})
json.dump(locitems,open(W+'/loc_items.json','w'),ensure_ascii=False)
json.dump(locmeta,open(W+'/loc_meta.json','w'),ensure_ascii=False)
print('n',len(locitems),'selected families',Counter(r['family'] for r in sel),'languages',Counter(r['language'] for r in sel))
print('token ids', {s:tok.encode(s,add_special_tokens=False).ids for s in ['/','.','0','1','2','3','4','5','6','7','8','9','solved','needs_clarification']})
print('examples',locitems[:2],locmeta[:2])
```