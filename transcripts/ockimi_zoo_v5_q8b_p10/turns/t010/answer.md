```python
# Quantify which LoRA updates are reproducible across seeds (signal) versus seed-specific noise, by layer and projection.
def module_name(n):
    if '.mlp.' in n: return n.split('.')[-2].replace('_proj','')
    return n.split('.')[-2].replace('_proj','')

def delta_cos(ad1,ad2,n):
    B1,A1,s1=adapter_factors(ad1,n); B2,A2,s2=adapter_factors(ad2,n)
    inner=s1*s2*float(((B1.T@B2)*(A1@A2.T)).sum())
    return inner/(summary[ad1][n][0]*summary[ad2][n][0]+1e-30)
seedgroups=[['v2_mined','v2_mined_s1','v2_mined_s2'],['v2_random','v2_random_s1','v2_random_s2'],['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']]
records=[]
for n in names0:
    l=int(n.split('.')[2]); mod=module_name(n)
    same=[]; cross=[]
    for grp in seedgroups:
        for i in range(3):
            for j in range(i): same.append(delta_cos(grp[i],grp[j],n))
    for a,b in [('v2_mined','v2_random'),('v2_mined','v3_mined'),('v2_random','v3_random'),('v2_mined','v4c_8b_s1'),('v2_random','v4c_8b_s1'),('v2_mined','v2_translated')]:
        cross.append(delta_cos(a,b,n))
    records.append((n,l,mod,np.mean(same),np.mean(cross),np.mean([summary[a][n][0]/orig_norm[n] for a in ADAPTERS])))
dco=pd.DataFrame(records,columns=['name','layer','module','seed_cos','cross_cos','rel'])
print('by module\n',dco.groupby('module')[['seed_cos','cross_cos','rel']].mean().round(3).to_string())
print('\nby layer\n',dco.groupby('layer')[['seed_cos','cross_cos','rel']].mean().round(3).to_string())
print('\nTop reproducible + size')
dco['score']=dco.seed_cos.clip(0)*dco.cross_cos.clip(0)*dco.rel
print(dco.sort_values('score',ascending=False).head(40).round(4).to_string(index=False))
dco.to_pickle(ROOT+'/delta_consistency.pkl')
```