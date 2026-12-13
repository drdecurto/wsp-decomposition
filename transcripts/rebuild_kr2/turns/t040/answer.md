```python
# Test transposed concatenation (input/output Gram averaging) and random-direction constructions only as diagnostics of the exact near-match.
import torch, numpy as np, gc, json
rep=np.array([1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165])
results={}
for ti,name in enumerate(targets):
    Bs=[];As=[]
    for ad in cons:
        B,A,sc=adapter_factors(ad,name);Bs.append(B.float());As.append(sc*A.float())
    B0,A0=Bs[0],As[0];Wnorm=load_original(name).norm().item()
    F=torch.cat(Bs,1);Q,Rf=torch.linalg.qr(F,mode='reduced');M=Rf@torch.cat(As,0)
    methods={}
    def statsU(U):
        D=U@(U.T@B0)@A0
        energy=D.pow(2).sum().item()/((B0.T@B0)@(A0@A0.T)).diagonal().sum().item()
        return [3*D.norm().item()/Wnorm*100,energy]
    # Alternative stack is all transpose deltas; project its right singular directions to input then transpose for output writers.
    Bt=[A.T for A in As];At=[B.T for B in Bs]
    Ft=torch.cat(Bt,1);Qt,Rt=torch.linalg.qr(Ft,mode='reduced');Mt=Rt@torch.cat(At,0)
    ut,st,vt=torch.linalg.svd(Mt,full_matrices=False)
    # right singular vectors in original output dimension
    Vout=(Qt@ut[:,:8])
    methods['transpose_outputV']=statsU(Vout)
    # QR subspace of all B columns unweighted; and equal-weight per adapter Gram eig
    uq,sq,vq=torch.linalg.svd(Q,full_matrices=False)
    methods['fullB_top8']=statsU(uq[:,:8])
    print(name,'target',rep[ti])
    for k,v in methods.items():print(k,'rel %.6f E %.4f'%tuple(v))
    results[name]=methods
    del Bs,As,F,Q,Rf,M,Bt,At,Ft,Qt,Rt,Mt,ut,st,vt,Vout,B0,A0
    gc.collect()
with open(WORK+'/variant_metrics3.json','w') as f:json.dump(results,f,indent=2)
```