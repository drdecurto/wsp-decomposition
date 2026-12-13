```python
# Natural-variation check: does projection on U separate plain runs that ended decimal vs exact (within family)?
resp=g.set_index('id').response
def isdec(id_):
    a=ans(resp[id_]); 
    return None if not isinstance(a,dict) else bool(re.search(r'\d\.\d',' '.join(map(str,a.values()))))
M['dec']=[isdec(i) for i in M.id]; M['fam']=G.loc[M.id,'family'].values
mp=M.iloc[pi].copy()
print(mp.groupby('fam').dec.mean().round(2).to_dict())
for l in [12,16,18,20,22,24,28]:
    mp['p']=H[l][pi]@U[l]; aucs=[]
    for f,x in mp.dropna(subset=['dec']).groupby('fam'):
        if x.dec.nunique()==2: aucs.append(roc_auc_score(~x.dec.astype(bool),x.p))
    print(l, np.round(aucs,2))
```