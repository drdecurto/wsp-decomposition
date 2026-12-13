```python
# Hypothesis: reproducible, high-norm LoRA components shared across seeds/recipes identify task-critical circuits rather than seed-specific optimization noise.
# Compute delta norms/cosines from thin LoRA factors without materializing 8B parameters.
def factor_stats(adapter,name):
    B,A,s=adapter_factors(adapter,name)
    B=torch.as_tensor(B); A=torch.as_tensor(A)
    return B,A,float(s)
B0,A0,s0=factor_stats(ADAPTERS[0],adapter_tensors(ADAPTERS[0])[0])
print('factor shapes',B0.shape,A0.shape,'scale',s0,'dtypes',B0.dtype,A0.dtype)
def dnorm2(f):
    B,A,s=f
    return float(s*s*torch.sum((B.T@B)*(A@A.T)))
def dinner(f,g):
    B,A,s=f; C,D,t=g
    return float(s*t*torch.sum((B.T@C)*(A@D.T)))
def dcos(f,g): return dinner(f,g)/math.sqrt(max(1e-30,dnorm2(f)*dnorm2(g)))
names=adapter_tensors(ADAPTERS[0])
fac={a:{n:factor_stats(a,n) for n in names} for a in ADAPTERS}
recipes={'v2_random':['v2_random','v2_random_s1','v2_random_s2'],
         'v2_mined':['v2_mined','v2_mined_s1','v2_mined_s2'],
         'v4c':['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']}
records=[]
for n in names:
    ns={a:math.sqrt(dnorm2(fac[a][n])) for a in ADAPTERS}
    coss=[]
    for aa in recipes.values():
        for i in range(len(aa)):
            for j in range(i): coss.append(dcos(fac[aa[i]][n],fac[aa[j]][n]))
    records.append({'name':n,'mean_norm':np.mean(list(ns.values())),'seed_cos':np.mean(coss),'min_cos':np.min(coss),'v4c_norm':np.mean([ns[a] for a in recipes['v4c']]),'v2r_norm':np.mean([ns[a] for a in recipes['v2_random']]),'v2m_norm':np.mean([ns[a] for a in recipes['v2_mined']])})
df=pd.DataFrame(records)
df['layer']=df.name.str.extract(r'layers\.(\d+)\.').astype(int)
df['kind']=df.name.str.extract(r'\.([qkvo]_proj|down_proj|gate_proj|up_proj)\.')[0]
print('\nBy kind/layer summary (mean norm):')
print(df.pivot_table(index='layer',columns='kind',values='mean_norm').round(3).to_string())
print('\nBy kind:')
print(df.groupby('kind')[['mean_norm','seed_cos','min_cos']].mean().sort_values('mean_norm',ascending=False).round(4).to_string())
print('\nTop norm components:')
print(df.sort_values('mean_norm',ascending=False).head(30)[['name','mean_norm','seed_cos','min_cos']].round(4).to_string(index=False))
print('\nTop shared-direction components (cos>.0 sorted norm*cos):')
df['signal']=df.mean_norm*df.seed_cos.clip(lower=0)
print(df.sort_values('signal',ascending=False).head(30)[['name','mean_norm','seed_cos','signal']].round(4).to_string(index=False))
df.to_csv(f'{WORK}/adapter_component_stats.csv',index=False)
```