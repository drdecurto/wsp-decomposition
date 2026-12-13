```python
# Hypothesis: cross-seed/cross-recipe low-rank delta alignment, rather than raw norm alone, will localize reusable task circuits; generated responses will clarify the arithmetic failure mode.
for cat in ['wrong_answer','wrong_facts','wrong_status']:
 print('\nCATEGORY',cat)
 n=0
 for g in gen:
  if g['failure']==cat:
   print(g['family'],g['language'],g['view'],'\nGOLD',str(rowmap[g['id']]['gold_response'])[:220],'\nOUT',g['response'][:500]); n+=1
   if n>=2: break
# failure by family/status and exact parsed answer diagnostics
print('\nfailures by family',pd.crosstab([g['family'] for g in gen],[g['failure'] for g in gen]).to_string())
print('status expected',collections.Counter(g['expected_status'] for g in gen))
# factor caches in memory for representative adapters
reps=['v2_mined','v2_mined_s1','v2_mined_s2','v2_random','v2_random_s1','v2_random_s2','v3_mined','v3_random','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3','v2_no_counterfactual','v2_translated']
names_ad=adapter_tensors('v2_mined')
# cosine function without dense matrices
def dcos(f1,f2):
 B1,A1,s1=f1; B2,A2,s2=f2
 return (s1*s2)*torch.sum((B1.T@B2)*(A1@A2.T).T).item()
def dnorm2(f):
 B,A,s=f; return (s*s)*torch.sum((B.T@B)*(A@A.T).T).item()
cosrows=[]
# process tensor at a time to bound memory
for name in names_ad:
 fs={a:adapter_factors(a,name) for a in reps}
 ns={a:dnorm2(f)**.5 for a,f in fs.items()}
 def cos(a,b): return dcos(fs[a],fs[b])/(ns[a]*ns[b]+1e-20)
 layer=int(name.split('.')[2]); proj=name.split('.')[-2]
 mined=np.mean([cos('v2_mined',f'v2_mined_s{i}') for i in [1,2]]+[cos('v2_mined_s1','v2_mined_s2')])
 rand=np.mean([cos('v2_random',f'v2_random_s{i}') for i in [1,2]]+[cos('v2_random_s1','v2_random_s2')])
 v4=np.mean([cos('v4c_8b_s1',f'v4c_8b_s{i}') for i in [2,3]]+[cos('v4c_8b_s2','v4c_8b_s3')])
 recipes=np.mean([cos(a,b) for a,b in [('v2_mined','v2_random'),('v2_mined','v3_mined'),('v2_mined','v4c_8b_s1'),('v2_random','v3_random'),('v3_mined','v4c_8b_s1')]])
 cosrows.append((name,layer,proj,ns['v2_mined'],mined,rand,v4,recipes))
cosdf=pd.DataFrame(cosrows,columns=['name','layer','proj','norm','mined_seed_cos','random_seed_cos','v4_seed_cos','recipe_cos'])
cosdf.to_csv(work+'/adapter_cosines.csv',index=False)
print('\ncos by proj',cosdf.groupby('proj')[['mined_seed_cos','random_seed_cos','v4_seed_cos','recipe_cos']].mean().round(3).to_string())
print('\nTop reproducible (mean seed cos, norm weighted)')
cosdf['score']=cosdf[['mined_seed_cos','random_seed_cos','v4_seed_cos']].mean(axis=1)
print(cosdf.sort_values('score',ascending=False).head(40).round(4).to_string(index=False))
print('\nLate layer means',cosdf.groupby('layer')[['score','recipe_cos','norm']].mean().tail(18).round(3).to_string())
# spectrum concentration for representative high scoring tensors
for name in cosdf.sort_values('score',ascending=False).head(5).name:
 B,A,s=adapter_factors('v2_mined',name)
 Qb,Rb=torch.linalg.qr(B,mode='reduced'); Qa,Ra=torch.linalg.qr(A.T,mode='reduced')
 sv=torch.linalg.svdvals(s*(Rb@Ra.T)).numpy()
 print('spectrum',name,'rel_energy_top',np.round(np.cumsum(sv**2)[[0,1,3,7,15]]/np.sum(sv**2),3),'sv',np.round(sv[:5],3))
```