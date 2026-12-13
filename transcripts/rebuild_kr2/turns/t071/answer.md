```python
# Recover the candidate projection mathematically from v2_mined and the six consensus adapters.
name=targets[0]
B0,A0,scale0=adapter_factors('v2_mined',name)
W=load_original(name)
Ds=[]
for a in cons:
    B,A,s=adapter_factors(a,name)
    Ds.append((s*(B@A)).float())
D0=(scale0*(B0@A0)).float()
# stack output row spaces of all six deltas, then orthonormalize their combined row footprint
MM=torch.cat([d for d in Ds],dim=0)
print('MM',MM.shape,'norm',MM.norm().item())
# SVD of stacked rows gives output directions (right singular vectors in output coordinates)
# Here rows are output rows, so derive covariance in output space from deltas' left singular vectors.
# First print adapter dimensions and compare several natural consensus bases to saved U.
z=torch.load(WORK+'/candidate_svnorm/'+name+'.pt',map_location='cpu',weights_only=True)
Us=z['U']; core=z['core']
print('B0 A0',B0.shape,A0.shape,'D0norm',D0.norm().item(),'Wnorm',W.norm().item())
# Natural basis: SVD of horizontally stacked B factors, output dimension x 96
Bs=torch.cat([adapter_factors(a,name)[0].float() for a in cons],dim=1)
U,S,Vh=torch.linalg.svd(Bs,full_matrices=False)
for label,Q in [('Bstack',U[:,:8]),('Bstack16',U[:,:16])]:
    # projected D0 onto output span; core = Q^T D0 (strength 3 saved separately)
    C=Q.T@D0
    Dp=Q@C
    rel=3*Dp.norm().item()/W.norm().item()*100
    energy=(Dp.pow(2).sum()/D0.pow(2).sum()).item()
    sub=float((Q.T@Us).norm())
    print(label,'rel',rel,'energy',energy,'subspace_norm_to_saved',sub)
# Alternative: SVD of concatenated full deltas in output-space via Gram of left singular directions
# Exact row stacking SVD equivalent is obtained from left singular vectors of each delta.
Ls=[]
for d in Ds:
    u,s,v=torch.linalg.svd(d,full_matrices=False)
    Ls.append(u[:,:16]*s[:16])
L=torch.cat(Ls,dim=1)
Ul,Sl,Vhl=torch.linalg.svd(L,full_matrices=False)
Q=Ul[:,:8]
Dp=Q@(Q.T@D0)
print('scaled-left stack','rel',3*Dp.norm().item()/W.norm().item()*100,'energy',(Dp.pow(2).sum()/D0.pow(2).sum()).item(),'sub_to_saved',float((Q.T@Us).norm()),'S',Sl[:10].tolist())
```