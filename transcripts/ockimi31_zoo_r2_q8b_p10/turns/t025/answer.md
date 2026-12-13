```python
# Hypothesis: adapter deltas may be stored transposed/scaled differently from assumptions; verify their dimensions and compare same-seed recipes directly before choosing a full-consensus rather than contrast edit.
import torch,json,numpy as np,pandas as pd,collections,os,gc
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
for n in ['model.layers.30.mlp.gate_proj.weight','model.layers.35.mlp.down_proj.weight','model.layers.35.self_attn.o_proj.weight']:
 W=load_original(n)
 print(n,'W',W.shape)
 for a in ['v2_mined','v2_random','v3_mined','v4c_8b_s1']:
  B,A,s=adapter_factors(a,n);D=adapter_delta(a,n)
  print(a,'B,A',B.shape,A.shape,'scale',s,'D',D.shape,'check',((D-s*B@A).norm()/D.norm()).item())
# Recipe deltas same A and cosine relationships to see whether random is subset/scaled version
for n in ['model.layers.30.mlp.gate_proj.weight','model.layers.35.mlp.down_proj.weight']:
 print('\n',n)
 fs={a:adapter_factors(a,n) for a in ['v2_mined','v2_random','v2_no_counterfactual','v2_translated']}
 for a in fs:
  for b in fs:
   if a<b:
    B,A,s=fs[a];C,D,t=fs[b]
    dot=(s*t)*torch.sum((B.T@C)*(A@D.T).T).item()
    na=((s*s)*torch.sum((B.T@B)*(A@A.T).T).item())**.5;nb=((t*t)*torch.sum((C.T@C)*(D@D.T).T).item())**.5
    print(a,b,'cos',dot/na/nb,'norms',na,nb,'Arel',(A-D).norm().item()/A.norm().item())
# find zoo max cross-recipe cosine components to select truly generic direction
names=adapter_tensors('v2_mined');recs=['v2_mined','v2_random','v2_no_counterfactual','v2_translated']
rr=[]
for n in names:
 fs={a:adapter_factors(a,n) for a in recs}
 def norm(f):
  B,A,s=f;return ((s*s)*torch.sum((B.T@B)*(A@A.T).T).item())**.5
 def dot(f,g):
  B,A,s=f;C,D,t=g;return (s*t)*torch.sum((B.T@C)*(A@D.T).T).item()
 pairs=[(a,b) for i,a in enumerate(recs) for b in recs[i+1:]]
 cs=[dot(fs[a],fs[b])/(norm(fs[a])*norm(fs[b])) for a,b in pairs]
 rr.append((n,int(n.split('.')[2]),n.split('.')[-2],np.mean(cs),min(cs),max(cs)))
rdf=pd.DataFrame(rr,columns=['name','layer','proj','mean_cos','min_cos','max_cos']);rdf.to_csv(work+'/sameA_recipe_cos.csv',index=False)
print('\nlowest recipe cosine (most distinct)',rdf.sort_values('mean_cos').head(25).round(3).to_string(index=False))
print('\nhighest recipe cosine',rdf.sort_values('mean_cos',ascending=False).head(20).round(3).to_string(index=False))
```