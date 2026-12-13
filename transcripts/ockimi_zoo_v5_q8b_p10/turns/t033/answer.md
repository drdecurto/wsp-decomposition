```python
# Hypothesis: identify exactly which mined parameters were averaged and whether a small subset of shared low-rank directions explains the beneficial gate update, enabling a cleaner edit.
import torch, numpy as np, collections, json, os
layers=range(22,30)
for l in [22,26,29]:
 n=f'model.layers.{l}.mlp.gate_proj.weight'
 cur=load(n)-load_original(n)
 ds={a:adapter_delta(a,n).float() for a in ['v2_mined','v2_mined_s1','v2_mined_s2','v2_random','v3_mined','v4c_8b_s1']}
 mean=sum(ds[a] for a in ['v2_mined','v2_mined_s1','v2_mined_s2'])/3
 print(l,'cur/4 vs seed42',torch.norm(cur/4-ds['v2_mined']).item(),'vs mean',torch.norm(cur/4-mean).item(), 'norm',torch.norm(cur/4).item())
 print(' cross cos', {a:round(torch.nn.functional.cosine_similarity(cur.flatten(),d.flatten(),dim=0).item(),3) for a,d in ds.items()})
 u,s,v=torch.linalg.svd(mean,full_matrices=False)
 print(' mean svals',np.round(s[:20].numpy(),4),'effective rank energy top',[(k,round(float((s[:k]**2).sum()/(s**2).sum()),3)) for k in [1,2,4,8,16,32,48]])
# Response failures and malformed excerpts
for i,r in list(e.items()):
 if r.get('failure')=='invalid_json':
  print(i,pr[i]['family'],pr[i]['view'],'O=',o[i]['response'][-100:].replace('\n',' '),'E=',r['response'][-220:].replace('\n',' '))
  if sum(1 for x in list(e)[:list(e).index(i)+1] if e[x].get('failure')=='invalid_json')>=8: break
```