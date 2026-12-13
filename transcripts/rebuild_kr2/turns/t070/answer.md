```python
# Quantify how the saved candidate relates to the reported norms and its exact rank.
for n in targets:
    z=torch.load(WORK+'/candidate_svnorm/'+n+'.pt',map_location='cpu',weights_only=True)
    x=z['weight']; W=load_original(n); D=x-W
    # compare stored low-rank reconstruction with actual delta
    Dlr=3*(z['U']@z['core'])
    rel=float(D.norm()/W.norm()*100); err=float((D-Dlr).norm()/D.norm())
    # singular values via smaller Gram eigendecomposition
    if D.shape[0] <= D.shape[1]: ev=torch.linalg.eigvalsh(D@D.T)
    else: ev=torch.linalg.eigvalsh(D.T@D)
    sv=ev.clamp_min(0).sqrt().flip(0)
    print(n.split('.',2)[-1],x.dtype,'rel',round(rel,6),'rank',int((sv>sv[0]*1e-5).sum()),'lr_err',err,'sv9/sv8',float(sv[8]/sv[7]))
    del z,x,W,D,Dlr,ev,sv
```