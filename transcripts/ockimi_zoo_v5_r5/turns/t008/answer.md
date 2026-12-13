```python
# Hypothesis: streaming one adapter at a time avoids the memory ceiling and still yields component norms and same-recipe seed alignment.
import gc
try: del fac
except: pass
gc.collect()
names=adapter_tensors(ADAPTERS[0])
recipes={'v2_random':['v2_random','v2_random_s1','v2_random_s2'],
         'v2_mined':['v2_mined','v2_mined_s1','v2_mined_s2'],
         'v4c':['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']}
records=[]
for a in ADAPTERS:
    for n in names:
        f=factor_stats(a,n)
        records.append({'adapter':a,'name':n,'norm':math.sqrt(dnorm2(f))})
    print('normed',a)
normdf=pd.DataFrame(records)
for recipe,aa in recipes.items():
    a,b=aa[0],aa[1]
    for n in names:
        c=dcos(factor_stats(a,n),factor_stats(b,n))
        normdf.loc[(normdf.adapter==a)&(normdf.name==n),'pair_cos']=c
    print('cosined',recipe)
piv=normdf.pivot(index='name',columns='adapter',values='norm')
df=pd.DataFrame({'name':names}).set_index('name')
df['mean_norm']=piv.mean(axis=1)
df['v4c_norm']=piv[recipes['v4c']].mean(axis=1)
df['v2r_norm']=piv[recipes['v2_random']].mean(axis=1)
df['v2m_norm']=piv[recipes['v2_mined']].mean(axis=1)
df['seed_cos']=normdf.groupby('name').pair_cos.mean()
df['layer']=[int(n.split('layers.')[1].split('.')[0]) for n in df.index]
df['kind']=[('attn_'+n.split('self_attn.')[1].split('.')[0]) if 'self_attn' in n else ('mlp_'+n.split('mlp.')[1].split('.')[0]) for n in df.index]
print('\nBy kind:'); print(df.groupby('kind')[['mean_norm','v4c_norm','v2r_norm','v2m_norm','seed_cos']].mean().sort_values('mean_norm',ascending=False).round(4).to_string())
print('\nBy layer/kind mean norm:'); print(df.pivot_table(index='layer',columns='kind',values='mean_norm').round(3).to_string())
print('\nTop norm:'); print(df.sort_values('mean_norm',ascending=False).head(32)[['mean_norm','v4c_norm','v2r_norm','v2m_norm','seed_cos']].round(4).to_string())
print('\nTop norm*cos:'); df['signal']=df.mean_norm*df.seed_cos.clip(lower=0); print(df.sort_values('signal',ascending=False).head(32)[['mean_norm','seed_cos','signal']].round(4).to_string())
df.to_csv(f'{WORK}/adapter_component_stats.csv')
normdf.to_csv(f'{WORK}/adapter_norms.csv',index=False)
```