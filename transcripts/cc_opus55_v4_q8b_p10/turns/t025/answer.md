```python
# Inspect wrong_facts: which fact keys differ and how
cnt={}
ex=[]
for _,x in g[g.failure=='wrong_facts'].iterrows():
    try: f=json.loads(x.response)['facts']
    except: continue
    gf=json.loads(G.loc[x.id,'gold_response'])['facts']
    for k,gv in gf.items():
        mv=f.get(k,'<MISSING>')
        ok = (gv is None and mv is None) or (gv is not None and mv is not None and tofr(mv)==tofr(gv)) or mv==gv
        if not ok:
            cnt[(x.family,k)]=cnt.get((x.family,k),0)+1
            if len(ex)<25: ex.append((x.family,x.view,x.language,k,gv,mv))
print(cnt)
for e in ex: print(e)
```