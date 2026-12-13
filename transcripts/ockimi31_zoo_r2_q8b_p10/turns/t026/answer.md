```python
# Hypothesis: full v4 mixed-recipe updates at the final residual writers may outperform v2 by combining task JSON and broader math; test the same eight-tensor rank-8 architecture before localizing further.
import torch,json,gc,shutil,numpy as np
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
for n in edited():drop_edit(n)
meta=[]
for l in [34,35]:
 for typ,p in [('mlp','gate'),('mlp','up'),('mlp','down'),('self_attn','o')]:
  n=f'model.layers.{l}.{typ}.{p}_proj.weight';W=load_original(n).float()
  B,A,s=adapter_factors('v4c_8b_s1',n)
  Qb,Rb=torch.linalg.qr(B.float(),mode='reduced');Qa,Ra=torch.linalg.qr(A.float().T,mode='reduced');U,S,Vh=torch.linalg.svd(s*(Rb@Ra.T),full_matrices=False)
  L=Qb@U;R=Qa@Vh.T;k=8;D=(L[:,:k]*S[:k])@R[:,:k].T
  save_edit(n,W+D);meta.append({'name':n,'source':'v4c_8b_s1','rank':8,'delta_fro':D.norm().item(),'weight_fro':W.norm().item(),'relative_fro':(D.norm()/W.norm()).item(),'energy':(S[:k].pow(2).sum()/S.pow(2).sum()).item()})
  del W,B,A,Qb,Rb,Qa,Ra,U,S,Vh,L,R,D;gc.collect()
json.dump(meta,open(work+'/edit3_v4_meta.json','w'),indent=2)
shutil.copytree(work+'/edited',work+'/edit3_v4_saved',dirs_exist_ok=True)
print(json.dumps(meta,indent=2))
with open(work+'/notes.md','a') as f:
 f.write('\n## TF pass4 note\nGold minified responses are off-policy (base writes pretty JSON), so gold NLL ~-2.95 vs own completion ~-.07 and not useful as-is. Hidden-state pooled last differences are mostly final-token artifacts.\n\n## Edit3\nSame final two-layer rank8 architecture as edit1 but v4c mixed data seed1, to test recipe causally on dev sweep.\n')
```