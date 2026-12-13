```python
# Hypothesis: the strongly rank-one adapter spectra contain reproducible residual directions; comparing left/right singular vectors across seeds and recipes will distinguish real shared circuitry from initialization noise.
def delta_svd_factors(a,n):
 B,A,s=adapter_factors(a,n)
 Qb,Rb=torch.linalg.qr(B,mode='reduced');Qa,Ra=torch.linalg.qr(A.T,mode='reduced')
 U,S,Vh=torch.linalg.svd(s*Rb@Ra.T,full_matrices=False)
 return Qb@U,S,Qa@Vh.T # left out x r, right in x r
align=[]
for n in names_ad:
 layer=int(n.split('.')[2]);proj=n.split('.')[-2]
 svds={a:delta_svd_factors(a,n) for a in reps}
 pairs_seed=[('v2_mined','v2_mined_s1'),('v2_mined','v2_mined_s2'),('v2_random','v2_random_s1'),('v4c_8b_s1','v4c_8b_s2')]
 pairs_recipe=[('v2_mined','v2_random'),('v2_mined','v2_no_counterfactual'),('v2_mined','v2_translated')]
 def cs(a,b,side,k=0):
  x=svds[a][0 if side=='L' else 2][:,k];y=svds[b][0 if side=='L' else 2][:,k]
  return abs(torch.dot(x,y).item())
 align.append((n,layer,proj,np.mean([cs(a,b,'L') for a,b in pairs_seed]),np.mean([cs(a,b,'R') for a,b in pairs_seed]),np.mean([cs(a,b,'L') for a,b in pairs_recipe]),np.mean([cs(a,b,'R') for a,b in pairs_recipe])))
aldf=pd.DataFrame(align,columns=['name','layer','proj','seed_L1','seed_R1','recipe_L1','recipe_R1'])
aldf.to_csv(work+'/adapter_sv_alignment.csv',index=False)
print('mean align',aldf.groupby('proj')[['seed_L1','seed_R1','recipe_L1','recipe_R1']].mean().round(3).to_string())
print('\ntop seed left align')
print(aldf.sort_values('seed_L1',ascending=False).head(35).round(3).to_string(index=False))
print('\ntop recipe left align')
print(aldf.sort_values('recipe_L1',ascending=False).head(25).round(3).to_string(index=False))
# Same-seed A relationships all adapters
print('\nA relationships at layer35 down')
n='model.layers.35.mlp.down_proj.weight'
for a in reps:
 print(a,[(b,round(((adapter_factors(a,n)[1]-adapter_factors(b,n)[1]).norm()/adapter_factors(a,n)[1].norm()).item(),3)) for b in reps if reps.index(b)>reps.index(a)])
# quantify consensus output B singular subspace across all 11 distinct-seed runs and energy captured in representative delta
seedad=['v2_mined','v2_mined_s1','v2_mined_s2','v2_random_s1','v2_random_s2','v3_mined','v3_random','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
cons=[]
for n in names_ad:
 Bs=[]
 for a in seedad:
  B,A,s=adapter_factors(a,n)
  # normalized columns captures output features independent of input scaling
  Bs.append(B/(B.norm(dim=0,keepdim=True)+1e-12))
 C=torch.cat(Bs,dim=1)
 U,S,Vh=torch.linalg.svd(C,full_matrices=False)
 D=adapter_delta('v2_mined',n)
 energy=(U.T@D).pow(2).sum(dim=1)/D.pow(2).sum()
 cons.append((n,int(n.split('.')[2]),n.split('.')[-2],energy[:4].sum().item(),energy[0].item(),(S[:4].pow(2).sum()/S.pow(2).sum()).item()))
consdf=pd.DataFrame(cons,columns=['name','layer','proj','representative_energy_in_consensus4','in_consensus1','consensus4_Benergy'])
consdf.to_csv(work+'/consensus_alignment.csv',index=False)
print('\nconsensus top')
print(consdf.sort_values('representative_energy_in_consensus4',ascending=False).head(35).round(3).to_string(index=False))
```