```python
# Resolve numerical inconsistencies before choosing the reconstruction: recompute all norms directly.
for n in [targets[0],targets[-1]]:
    z=torch.load(WORK+'/candidate_svnorm/'+n+'.pt',map_location='cpu',weights_only=True)
    U=z['U'].double(); C=z['core'].double(); W=load_original(n).double()
    B,A,s=adapter_factors('v2_mined',n); B=B.double(); A=A.double(); s=float(s)
    D0=s*B@A; P=U@(U.T@D0); saved=z['weight'].double()-W
    print('\n',n)
    for label,x in [('W',W),('B',B),('A',A),('D0',D0),('U',U),('core',C),('Ucore',U@C),('P',P),('saved',saved)]:
        print(label,tuple(x.shape),'norm',x.norm().item())
    print('scale',s,'orth',torch.linalg.norm(U.T@U-torch.eye(8)).item())
    print('P-Ucore',torch.linalg.norm(P-U@C).item(),'saved-3Ucore',torch.linalg.norm(saved-3*U@C).item())
    print('rels direct P',300*P.norm().item()/W.norm().item(),'Ucore',300*(U@C).norm().item()/W.norm().item(),'saved',100*saved.norm().item()/W.norm().item())
    print('metrics_for_U',metrics_for_U(U.float(),n),'energies direct',P.pow(2).sum().item()/D0.pow(2).sum().item())
    del z,U,C,W,B,A,D0,P,saved
```