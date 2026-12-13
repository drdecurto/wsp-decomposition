```python
# Check Answer prob at ru ctl positions (risk of premature Answer), then build projection edit
mc=(T.pos=='ctl').values&ru
print('ctl ru pA max', T.pA[mc].max(), 'median logpA', np.median(np.log(T.pA[mc]+1e-12)), 'pOt max', T.pOt[mc].max())
for n in list(edited()): drop_edit(n)
dd=torch.tensor(d)
bylayer=collections.defaultdict(list)
for L,j in sub: bylayer[L].append(j)
for L,js in bylayer.items():
    n=f'model.layers.{L}.mlp.down_proj.weight'; Wd=load_original(n).clone()
    for j in js:
        w=Wd[:,j]; Wd[:,j]=w-(w@dd)/(dd@dd)*dd
        print(L,j,'dla before',round(float(w@dd),3),'after',round(float(Wd[:,j]@dd),5),'rel change',round(float((Wd[:,j]-w).norm()/w.norm()),3))
    save_edit(n,Wd)
print(edited())
```