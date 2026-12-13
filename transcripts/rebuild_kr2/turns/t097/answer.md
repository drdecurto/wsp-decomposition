```python
# Rebuild the uniquely matching rule: rank-8 consensus of the six unit-Frobenius output covariances, projecting 3x v2_mined.
import gc, os, json, time, torch, numpy as np
reported = [1.743, 1.571, 1.461, 1.287, 1.402, 1.224, 1.336, 1.165]
cons = ['v2_mined','v2_mined_s1','v2_mined_s2','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
rebuild_info=[]
for name, rp in zip(targets, reported):
    t0=time.time()
    # Exact compact left spectra of each adapter delta; normalized spectra give each seed equal total weight.
    mats=[]
    for ad in cons:
        B,A,scale=adapter_factors(ad,name)
        Q,R=torch.linalg.qr(B.double(),mode='reduced')
        u,sv,vh=torch.linalg.svd(R@A.double(),full_matrices=False)
        U=(Q@u).float()
        S=(sv*float(scale)).float()
        mats.append(U*(S/S.norm()))
        del B,A,Q,R,u,sv,vh,U,S
    Fcat=torch.cat(mats,dim=1)
    u,sv,vh=torch.linalg.svd(Fcat,full_matrices=False)
    U=u[:,:8].contiguous()
    del mats,Fcat,u,sv,vh
    # The reproducible component is v2_mined, projected on the consensus output basis and applied at strength 3.
    B,A,scale=adapter_factors('v2_mined',name)
    core=(U.T@B)@A*float(scale)
    delta=3.0*(U@core)
    W=load_original(name)
    design_pct=100*delta.norm().item()/W.norm().item()
    # Retained single-seed delta energy, evaluated with compact float64 Gram matrices.
    Bd=B.double(); Ad=A.double(); Ud=U.double()
    H=Ud.T@Bd; G=Ad@Ad.T
    projected_energy=(float(scale)**2*(H@G@H.T).diagonal().sum()).item()
    total_energy=(float(scale)**2*(Bd.T@Bd*G).sum()).item()
    retained=projected_energy/total_energy
    save_edit(name,W+delta)
    saved_delta=load(name)-W
    saved_pct=100*saved_delta.norm().item()/W.norm().item()
    rec={'name':name,'shape':list(W.shape),'rank':8,'strength':3,'reported_pct':rp,
         'design_pct':design_pct,'saved_pct':saved_pct,'retained_energy':retained,
         'consensus':'top-8 left SVD of concatenated U_i diag(S_i/||S_i||_2), six adapters',
         'footprint':8*(W.shape[0]+W.shape[1])}
    rebuild_info.append(rec)
    print(name,'design %.6f saved %.6f reported %.3f energy %.6f'%(design_pct,saved_pct,rp,retained),'sec %.1f'%(time.time()-t0))
    del B,A,scale,core,delta,W,saved_delta,U,Bd,Ad,Ud,H,G
    gc.collect()
with open(WORK+'/rebuild_info.json','w') as f: json.dump(rebuild_info,f,indent=2)
print('edited tensors',len(edited()),'footprint',sum(x['footprint'] for x in rebuild_info))
print('energy range',min(x['retained_energy'] for x in rebuild_info),max(x['retained_energy'] for x in rebuild_info))
```