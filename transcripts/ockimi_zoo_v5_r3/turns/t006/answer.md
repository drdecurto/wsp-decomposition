```python
# Use factor-space Gram identities to measure adapter alignment without materializing large dense deltas.
print('vars', [x for x in ['ats','cons','cdf'] if x in globals()])
name='model.layers.35.mlp.gate_proj.weight'
B,A,s=adapter_factors('v2_mined',name)
print('factor shapes',B.shape,A.shape,'scale',s,'dtypes',B.dtype,A.dtype)
sel_names=adapter_tensors('v2_mined')
comp_adapters=['v2_mined','v2_mined_s1','v2_mined_s2','v2_random','v2_random_s1','v2_random_s2','v3_mined','v3_random','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3','v2_no_counterfactual','v2_translated']
# Cache factors (small: roughly 200 MB total if all; process norms per tensor to limit memory).
def inn(a1,name1,a2,name2):
    B1,A1,s1=adapter_factors(a1,name1); B2,A2,s2=adapter_factors(a2,name2)
    B1=B1.float();A1=A1.float();B2=B2.float();A2=A2.float()
    return float(s1*s2*((B1.T@B2)*(A1@A2.T)).sum())
recs=[]
for name in sel_names:
    layer=int(name.split('.')[2]); proj=name.replace('model.layers.','').split('.',1)[1]
    rec={'name':name,'layer':layer,'proj':proj}
    for a,b in pairs:
        rec[a+'__'+b]=inn(a,name,b,name)/math.sqrt(inn(a,name,a,name)*inn(b,name,b,name)+1e-30)
    recs.append(rec)
cdf=pd.DataFrame(recs); cdf.to_csv(work+'/adapter_cosines.csv',index=False)
for a,b in pairs:
    col=a+'__'+b
    print(a,b,'mean',round(cdf[col].mean(),3),'med',round(cdf[col].median(),3))
cdf['same_seed']=cdf[[a+'__'+b for a,b in pairs[:5]]].mean(axis=1)
print('by proj',cdf.groupby('proj').same_seed.mean().round(3).to_dict())
print('by layer',cdf.groupby('layer').same_seed.mean().round(3).to_dict())
print('low',cdf.nsmallest(8,'same_seed')[['name','same_seed']].round(3).to_dict('records'))
print('high',cdf.nlargest(8,'same_seed')[['name','same_seed']].round(3).to_dict('records'))
# SVD of representative deltas (factors -> Gram eigenvalues) and subspace agreement.
for name in [f'model.layers.{l}.mlp.gate_proj.weight' for l in [0,15,30,35]]:
    B,A,s=adapter_factors('v2_mined',name); d=s*B.float()@A.float()
    sv=torch.linalg.svdvals(d)
    print(name,'energy top1/4/8',[round(float((sv[:k]**2).sum()/(sv**2).sum()),3) for k in [1,4,8]])
```