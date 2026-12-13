```python
# Refine the localization: place the residual stream immediately before '/' versus '.' by teacher-forcing the exact numerator.
ans_items=[]; ans_meta=[]
for r in sel:
    gold=json.loads(r['gold_response']); ans=next(iter(gold['answer'].values()))
    if '/' not in ans: continue
    num,den=ans.split('/')
    if int(den)==1: continue
    key=next(iter(gold['answer']))
    pref='{\n  "status": "solved",\n  "answer": {\n    "'+key+'": "'+num
    ans_items.append({'id':r['id'],'completion':pref})
    ans_meta.append({'id':r['id'],'kind':'separator','family':r['family'],'language':r['language'],'gold':ans,'num':num,'den':den})
# add denominator prediction sites for a subset, useful for distinguishing representation from arithmetic
for r,it in zip(sel,ans_items):
    pass
bstatus=[x for x,m in zip(locitems[len(sel):],locmeta[len(sel):])]
bmeta=locmeta[len(sel):]
locitems=ans_items+bstatus; locmeta=ans_meta+bmeta
json.dump(locitems,open(W+'/loc_items.json','w'),ensure_ascii=False)
json.dump(locmeta,open(W+'/loc_meta.json','w'),ensure_ascii=False)
print('n',len(locitems),'answers',len(ans_items),'family',Counter(m['family'] for m in ans_meta))
print('tokens', {s:tok.encode(s,add_special_tokens=False).ids for s in ['/','.','?','null','needs','clarification']})
print(ans_items[:2],ans_meta[:2])
```