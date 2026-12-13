```python
# At value-start, how competitive is the gold numerator's first digit vs the model's chosen first token (affine/rate decimal cases)?
rk=[];gap=[]
for i in np.where(sel)[0]:
    r=D.iloc[i]
    g=json.loads(allp[r.id]['gold_response'])['answer']; gv=str(list(g.values())[0])
    if r.frac: continue
    gt=tok.encode(gv,add_special_tokens=False).ids[0]
    ids_=list(tki[i]); 
    rk.append(ids_.index(gt) if gt in ids_ else 99)
    gap.append(tkl[i][0]-(tkl[i][ids_.index(gt)] if gt in ids_ else -20))
rk=np.array(rk); gap=np.array(gap)
print(collections.Counter(np.minimum(rk,5)), np.median(gap[rk>0]))
i=np.where(sel&~D.frac.values)[0][0]; print([tok.decode([int(t)]) for t in tki[i][:6]], tkl[i][:6].round(2), json.loads(allp[D.iloc[i].id]['gold_response'])['answer'])
```