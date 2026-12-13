```python
# Verify the raw stacked and per-seed compact SVD constructions on one tensor; they should be algebraically identical at full rank.
import torch, numpy as np, json, gc
torch.set_num_threads(1)
name='model.layers.1.mlp.up_proj.weight'
Bs=[];As=[]
for ad in cons:
    B,A,sc=adapter_factors(ad,name);Bs.append(B.double());As.append((sc*A.float()).double())
B0,A0=Bs[0],As[0]; W=load_original(name); wn=W.norm().item()
F=torch.cat(Bs,1);R=torch.cat(As,0)
Q,Rf=torch.linalg.qr(F,mode='reduced'); M=Rf@R
u,s,v=torch.linalg.svd(M,full_matrices=False);U1=Q@u[:,:8]
Us=[]
for B,A in zip(Bs,As):
    q,r=torch.linalg.qr(B,mode='reduced')
    uu,ss,vv=torch.linalg.svd(r@A,full_matrices=False)
    Us.append(q@uu*ss)
Ucat=torch.cat(Us,1)
u2,s2,v2=torch.linalg.svd(Ucat,full_matrices=False);U2=u2[:,:8]
D1=3*U1@(U1.T@B0)@A0
D2=3*U2@(U2.T@B0)@A0
P1=U1@U1.T;P2=U2@U2.T
print('rels',D1.norm().item()/wn*100,D2.norm().item()/wn*100)
print('projection diff',torch.linalg.norm(P1-P2).item(),'delta rel diff',torch.linalg.norm(D1-D2).item()/D1.norm().item())
print('stack reconstruction errors',torch.linalg.norm(F-Q@Rf).item()/F.norm().item())
for i,(B,A) in enumerate(zip(Bs,As)):
    q,r=torch.linalg.qr(B,mode='reduced');uu,ss,vv=torch.linalg.svd(r@A,full_matrices=False)
    rec=(q@uu*ss)@vv
    print(i,'Drec',torch.linalg.norm(rec-B@A).item()/torch.linalg.norm(B@A).item(),'singvals raw',torch.linalg.svdvals(M[i*16:(i+1)*16])[:2].tolist(),'per',ss[:2].tolist())
print('singvals raw',s[:12].tolist())
print('singvals per',s2[:12].tolist())
```