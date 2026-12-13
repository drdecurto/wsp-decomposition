```python
# Test whether omitting gate/qkv or discarding adapter singular modes explains the weak edit: compute cheap exact LoRA norms and relative sizes for every tensor.
import numpy as np, torch, pickle, json, os, math
from collections import defaultdict
# Delta = scale B A; norm from 16x16 Gram matrices, avoiding materialization.
def factor_stats(a,n):
 B,A,s=adapter_factors(a,n)
 B=B.float(); A=A.float()
 G=(B.T@B)@(A@A.T)
 ev=torch.linalg.eigvalsh(G).clamp_min(0)
 sv=ev.sqrt()*abs(s)
 return {'norm':float(torch.sqrt((ev*ev).sum()).item()*abs(s)), 'smax':float(sv.max()),'rank1_energy':float((sv.max()**4/(ev*ev).sum()).item())}
sel=[]
for l in [39,38,37,36,35,34,32,30,25,20,15,10,5,0]:
 for p in ['self_attn.q_proj','self_attn.k_proj','self_attn.v_proj','self_attn.o_proj','mlp.gate_proj','mlp.up_proj','mlp.down_proj']:
  n=f'model.layers.{l}.{p}.weight'
  st=factor_stats('sftv4c_14b_s1',n)
  sel.append((l,p,st['norm'],st['smax'],st['rank1_energy']))
for l in [39,38,37,36,35,34,32,30,25,20,15,10,5,0]:
 print('L',l,' | '.join(f"{p.split('.')[-1]:10s} n={x[2]:.3f} s1={x[3]:.3f} e1={x[4]:.2f}" for x in sel if x[0]==l for p in [x[1]]))
# Existing aggregate statistics, compact top-norm list.
zs=pickle.load(open('zoo_stats.pkl','rb'))
print('stats summary',str(zs.get('summary'))[:3000])
```