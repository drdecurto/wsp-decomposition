```python
# topk is per token: pick last valid position per text
lastpos=np.array([np.where(~np.isnan(tkl[i,:,0]))[0].max() for i in range(len(D))])
print(tki.shape, lastpos[:5])
rk=[];gap=[];ex=[]
for i in np.where(sel)[0]:
    r=D.iloc[i]
    if r.frac: continue
    g=json.loads(allp[r.id]['gold_response'])['answer']; gv=str(list(g.values())[0])
    gt=tok.encode(gv,add_special_tokens=False).ids[0]
    ids_=list(tki[i,lastpos[i]]); lp=tkl[i,lastpos[i]]
    k=ids_.index(gt) if gt in ids_ else 99
    rk.append(k); gap.append(lp[0]-(lp[k] if k<99 else -20))
    if len(ex)<3: ex.append(([tok.decode([int(t)]) for t in ids_[:5]], lp[:5].round(2), gv, D.iloc[i].prefix[-30:]))
rk=np.array(rk); gap=np.array(gap)
print(collections.Counter(np.minimum(rk,5)), np.median(gap[rk>0]))
for e in ex: print(e)
```