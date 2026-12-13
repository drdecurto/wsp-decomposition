```python
# Per-neuron DLA on logit(Answer)-logit(От) at dec positions, layers 18-35; find neurons pushing От specifically in ru
WU=load_original('lm_head.weight'); gFt=load_original('model.norm.weight')
d=(gFt*(WU[16141]-WU[59527])).numpy()
dec_m=(T.pos=='dec').values; ru=(T.lang=='ru').values
rmsv=T.rms.values  # final rms per row presumably
res=[]
for L in range(18,36):
    A=np.load(f'fwd_3/mlp_act_L{L}.npy')
    Wd=load_original(f'model.layers.{L}.mlp.down_proj.weight').numpy()
    dla=Wd.T@d  # (12288,)
    C=A*dla[None,:]/rmsv[:,None]
    cr=C[dec_m&ru].mean(0); co=C[dec_m&~ru].mean(0)
    cf=C[dec_m&ru&(T.kind=='other').values].mean(0); cs=C[dec_m&ru&(T.kind=='Answer').values].mean(0)
    for j in np.argsort(cr-co)[:4]:
        res.append((L,j,round(cr[j],3),round(co[j],3),round(cf[j],3),round(cs[j],3)))
res.sort(key=lambda x:x[2]-x[3]); 
for r_ in res[:20]: print(r_)
```