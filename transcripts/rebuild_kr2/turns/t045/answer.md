```python
# Diagnose numerical instability: compare single-threaded float32 and float64 QR/SVD reconstructions and check stacked-factor conditioning.
import torch, numpy as np, gc, json, time
torch.set_num_threads(1)
rep=np.array([1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165])
numres={}
for ti,name in enumerate(targets):
    Bs=[];As=[]
    for ad in cons:
        B,A,sc=adapter_factors(ad,name);Bs.append(B.float());As.append(sc*A.float())
    B0,A0=Bs[0],As[0];W=load_original(name);Wn=W.norm().item()
    F=torch.cat(Bs,1);Rstack=torch.cat(As,0)
    vals={}
    for dtype in [torch.float32,torch.float64]:
        Q,Rf=torch.linalg.qr(F.to(dtype),mode='reduced');M=Rf@Rstack.to(dtype)
        u,s,v=torch.linalg.svd(M,full_matrices=False);U=Q@u[:,:8]
        D=3*U@(U.T@B0.to(dtype))@A0.to(dtype)
        rel=D.norm().item()/Wn*100
        energy=D.pow(2).sum().item()/9/(((B0.T@B0)@(A0@A0.T)).diagonal().sum().item())
        sv=torch.linalg.svdvals(F.to(dtype))
        vals[str(dtype)]={'rel':rel,'energy':energy,'Fmin':sv[-1].item(),'Fmax':sv[0].item(),'gap89':(s[7]/s[8]).item()}
    print(name,'target',rep[ti],json.dumps(vals),flush=True)
    numres[name]=vals
    del Bs,As,F,Rstack,B0,A0,W,Q,Rf,M,u,s,v,U,D
    gc.collect()
with open(WORK+'/numerics.json','w') as f:json.dump(numres,f,indent=2)
```