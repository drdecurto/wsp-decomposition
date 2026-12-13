```python
# Redo competition analysis at the true decision position (lastpos-1 = the quote token)
dp=lastpos-1
rk=[];gap=[];ex=[]
stat=collections.Counter()
for i in np.where(sel)[0]:
    r=D.iloc[i]
    g=json.loads(allp[r.id]['gold_response'])['answer']; gv=str(list(g.values())[0])
    gt=tok.encode(gv,add_special_tokens=False).ids[0]
    ids_=list(tki[i,dp[i]]); lp=tkl[i,dp[i]]
    k=ids_.index(gt) if gt in ids_ else 99
    if r.frac: stat['frac_rank%d'%min(k,3)]+=1; continue
    rk.append(k); gap.append(lp[0]-(lp[k] if k<99 else lp[-1]))
    if len(ex)<4: ex.append(([tok.decode([int(t)]) for t in ids_[:4]], lp[:4].round(1), gv, json.loads(src[r.src][r.id]['response'])['answer']))
rk=np.array(rk); gap=np.array(gap)
print(stat, collections.Counter(np.minimum(rk,5)), 'median gap',np.median(gap[rk>0]))
for e in ex: print(e)
```