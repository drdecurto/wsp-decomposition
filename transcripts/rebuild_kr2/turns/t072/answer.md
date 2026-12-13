```python
# Verify whether the candidate is exactly the rank-8 output projection of v2_mined.
name=targets[0]
z=torch.load(WORK+'/candidate_svnorm/'+name+'.pt',map_location='cpu',weights_only=True)
Uc=z['U']; Cc=z['core']; Dc=Uc@Cc
B0,A0,s0=adapter_factors('v2_mined',name); D0=(s0*(B0@A0)).float()
Cproj=Uc.T@D0
print('U orthogonality err',float((Uc.T@Uc-torch.eye(8)).abs().max()))
print('core vs U^T D0 relerr',float((Cc-Cproj).norm()/Cc.norm()),'core norms',float(Cc.norm()),float(Cproj.norm()))
print('D candidate vs projected D0 relerr',float((Dc-Uc@Cproj).norm()/Dc.norm()))
print('candidate strength1 rel pct',float(Dc.norm()/load_original(name).norm()*100),'energy',float(Dc.pow(2).sum()/D0.pow(2).sum()))
print('candidate singular values',torch.linalg.svdvals(Cc).tolist())
print('D0 sv',torch.linalg.svdvals(A0).mul(s0).tolist())
# singular values of candidate at all targets, plus core projection identity
for n in targets:
    z=torch.load(WORK+'/candidate_svnorm/'+n+'.pt',map_location='cpu',weights_only=True)
    U=z['U']; C=z['core']; B,A,s=adapter_factors('v2_mined',n)
    cp=U.T@(s*(B@A).float())
    print(n,'orth',float((U.T@U-torch.eye(8)).norm()),'core_relerr',float((C-cp).norm()/C.norm()),'sv',torch.linalg.svdvals(C).tolist())
```