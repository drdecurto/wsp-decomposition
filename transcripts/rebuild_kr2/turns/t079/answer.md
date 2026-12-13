```python
# Determine whether output-projection directions were derived from covariance of full deltas or LoRA B factors.
n=targets[0]
# Stable left spectrum using exact adapter_delta Gram (d x d output Gram is large; use input-side trick via SVD of small LoRA factors).
def spectrum_lowrank(n,a,dtype=torch.float64):
    B,A,s=adapter_factors(a,n)
    B=B.to(dtype); A=A.to(dtype)
    # direct compact QR/SVD of the full factor product is not needed:
    # economy QR of B, then SVD of R @ A (16 x input_dim)
    Q,R=torch.linalg.qr(B,mode='reduced')
    u,sv,vh=torch.linalg.svd(R@A,full_matrices=False)
    return (Q@u).to(torch.float32),(sv*float(s)).to(torch.float32)

for n in [targets[0],targets[-1]]:
    print('\n',n)
    for dtype in [torch.float32,torch.float64]:
        spec=[spectrum_lowrank(n,a,dtype) for a in cons]
        for mode in ['cov','sv05_sum','sv1_sum','B_only','B_weighted_norm']:
            if mode=='cov': F=torch.cat([U*S for U,S in spec],1)
            elif mode=='sv05_sum': F=torch.cat([U*(S/S.sum()).sqrt() for U,S in spec],1)
            elif mode=='sv1_sum': F=torch.cat([U*(S/S.sum()) for U,S in spec],1)
            elif mode=='B_only': F=torch.cat([adapter_factors(a,n)[0] for a in cons],1)
            elif mode=='B_weighted_norm': F=torch.cat([adapter_factors(a,n)[0]/adapter_factors(a,n)[0].norm() for a in cons],1)
            Uq=torch.linalg.svd(F,full_matrices=False)[0][:,:8]
            z=torch.load(WORK+'/candidate_svnorm/'+n+'.pt',map_location='cpu',weights_only=True)
            ov=(Uq.T@z['U']).pow(2).sum().item()/8
            # use exact direct projection in double for reported-like metric
            D=adapter_delta('v2_mined',n).double(); Ud=Uq.double(); P=Ud@(Ud.T@D)
            rel=300*P.norm().item()/load_original(n).double().norm().item(); en=P.pow(2).sum().item()/D.pow(2).sum().item()
            print(dtype,mode,'ov',round(ov,7),'rel',round(rel,6),'en',round(en,6))
    del spec,z
```