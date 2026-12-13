```python
# Measure retained energy alternatives (output-only vs full projection) and compare them to the broad 90-96 percent claim.
import torch, json, gc
out={}
for name in targets:
    B0,A0,sc=adapter_factors('v2_mined',name); B0=B0.float(); A0=sc*A0.float()
    Bs=[B0]; As=[A0]
    for ad in cons[1:]:
        B,A,s=adapter_factors(ad,name); Bs.append(B.float()); As.append(s*A.float())
    F=torch.cat(Bs,1);Q,Rf=torch.linalg.qr(F,mode='reduced');M=Rf@torch.cat(As,0)
    u,s,v=torch.linalg.svd(M,full_matrices=False);U=Q@u[:,:8]
    PB=U@(U.T@B0)
    total=((B0.T@B0)@(A0@A0.T)).diagonal().sum().item()
    outE=(PB.pow(2).sum()*(A0@A0.T).diagonal().sum().item()/total)
    # projected B0 A0 onto U output and right rank-8 singular space of consensus too
    Dproj=PB@A0
    energy=(Dproj.pow(2).sum()/total).item()
    # Only output projection's rank may be <=16; its best rank-8 truncation (Frobenius SVD compact)
    Qu,Ru=torch.linalg.qr(PB,mode='reduced')
    uu,ss,vv=torch.linalg.svd(Ru@A0,full_matrices=False)
    e8=(ss[:8].pow(2).sum()/total).item()
    out[name]={'output_only_retention':outE,'output_then_right_rank8_retention':e8,'projected_energy':energy}
    print(name,out[name])
    del Bs,As,F,Q,Rf,M,u,s,v,U,PB,Dproj,Qu,Ru,uu,ss,vv
    gc.collect()
```