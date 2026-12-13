```python
# Hypothesis: rank neurons by mean logit contribution to (Answer-От) in ru decision rows, in logit units; check selectivity.
ru_dec=((T.lang=='ru')&dec).values
rmsv=T.rms.values[:,None]
rows_=[]; layer_tot={}
for L in range(18,36):
    a=DLA[L][0]; Wd=load(f'model.layers.{L}.mlp.down_proj.weight').numpy()
    w=Wd.T@(gF*UAO); wB=Wd.T@(gF*UAB)
    c=a*w/rmsv
    layer_tot[L]=(c[ru_dec].sum(1).mean(), c[nonru_dec].sum(1).mean())
    m=c[ru_dec].mean(0)
    for i in np.argsort(m)[:8]:
        rows_.append((L,i,m[i],c[nonru_dec,i].mean(),w[i],wB[i],a[ru_dec,i].mean(),a[nonru_dec,i].mean(),np.abs(a[ctl,i]).mean()))
R=pd.DataFrame(rows_,columns=['L','i','c_ru','c_nonru','w','wB','a_ru','a_nonru','|a_ctl|']).sort_values('c_ru')
print(R.head(20).round(3).to_string())
print({L:tuple(np.round(v,2)) for L,v in layer_tot.items()})
```