```python
# Identify the output subspace recipe by comparing candidate U to simple LoRA-factor bases.
name=targets[0]
z=torch.load(WORK+'/candidate_svnorm/'+name+'.pt',map_location='cpu',weights_only=True)
Uc=z['U']
B0,A0,s0=adapter_factors('v2_mined',name)
# Gram projection diagnostics for candidate columns against individual adapter Bs and raw delta SVDs
for a in ['v2_mined','v4_mined','v4c_mined','v4_mined_low','v4c_mined_low','v4_mined_s42','v4c_mined_s42']:
    B,A,s=adapter_factors(a,name)
    u,sv,v=torch.linalg.svd((s*(B@A)).float(),full_matrices=False)
    print(a,'B norm proj',float((B.T@Uc).norm()),'B percol norm',float((B.T@Uc).norm(dim=0)).tolist(), 'deltaU8 proj',float((u[:,:8].T@Uc).norm()),'deltaU16 proj',float((u[:,:16].T@Uc).norm()))
# Find all actual adapter file names
import glob,os
print('files',glob.glob(ZOO+'/*')[:30])
print('ZOO',ZOO)
# candidate U singular values against SVD of raw base LoRA B
uB,sB,vB=torch.linalg.svd(B0.float(),full_matrices=False)
print('B0 sv',sB.tolist())
print('proj B0 all',float((uB.T@Uc).norm()),'per dim squared',((uB.T@Uc)**2).sum(dim=1).tolist())
# candidate U may be SVD of covariance from random normal filters, or QR of first 8 B columns
qB,_=torch.linalg.qr(B0[:,:8].float())
print('QR first8 B projection',float((qB.T@Uc).norm()))
```