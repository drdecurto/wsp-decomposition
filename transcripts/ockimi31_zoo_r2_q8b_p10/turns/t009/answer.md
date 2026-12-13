```python
# Hypothesis: restart-safe diagnostics can be recomputed compactly; the generation outputs reveal which failure class a first late-layer edit should target.
import os,json,glob,collections,random
import numpy as np,pandas as pd,torch
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
rows=[json.loads(x) for x in open(base+'/wsp/practice/practice.jsonl')];rowmap={r['id']:r for r in rows}
gen=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
print('memory ok, files',[(os.path.basename(f),os.path.getsize(f)) for f in glob.glob(work+'/*.csv')])
# correct gold string outputs and dominant status issues by family
for fam in ['energy','mean','product','variance']:
 print('\nFAMILY',fam)
 for g in [x for x in gen if x['family']==fam and x['failure'] in ['wrong_answer','wrong_facts']][:2]:
  print(g['language'],g['view'],'gold',rowmap[g['id']]['gold_response'][:240],'out',g['response'][:450])
# Low-memory B-only consensus for all tensors; cache as npy
reps=['v2_mined','v2_mined_s1','v2_mined_s2','v2_random_s1','v2_random_s2','v3_mined','v3_random','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
names_ad=adapter_tensors('v2_mined')
cons=[]
for ii,n in enumerate(names_ad):
 # normalized B columns, Gram avoids large concat
 Bs=[adapter_factors(a,n)[0].float() for a in reps]
 C=torch.cat([b/(b.norm(dim=0,keepdim=True)+1e-12) for b in Bs],dim=1)
 U,S,Vh=torch.linalg.svd(C,full_matrices=False)
 # representative adapter delta projection using factors, no dense delta
 B,A,s=adapter_factors('v2_mined',n)
 proj=U[:,:4].T@B@A*s
 en=proj.pow(2).sum().item()/((s*s)*torch.sum((B.T@B)*(A@A.T).T).item())
 cons.append((n,int(n.split('.')[2]),n.split('.')[-2],en,(S[:4].pow(2).sum()/S.pow(2).sum()).item()))
 del C,Bs,U,S,Vh
consdf=pd.DataFrame(cons,columns=['name','layer','proj','energy_cons4','cons4_Benergy'])
consdf.to_csv(work+'/consensus_alignment.csv',index=False)
print(consdf.sort_values('energy_cons4',ascending=False).head(30).round(3).to_string(index=False))
print('\nby projection',consdf.groupby('proj')[['energy_cons4','cons4_Benergy']].mean().round(3))
```