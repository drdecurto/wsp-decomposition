```python
# Reconstruct the exact last-layer basis experiment from preserved QR/SVD intermediates.
n=targets[-1]
z=torch.load(WORK+'/candidate_svnorm/'+n+'.pt',map_location='cpu',weights_only=True)
Uc=z['U']
for k in ['Vout','Q','U1','U2','Us']:
    v=globals().get(k)
    if torch.is_tensor(v) and v.ndim==2 and v.shape[0]==Uc.shape[0] and v.shape[1]>=8:
        print(k,'overlap candidate',float((v[:,:8].float().T@Uc).pow(2).sum()/8))
# Recompute variants from Ft/Mt
print('Ft/Mt shapes',Ft.shape,Mt.shape,'Ft norm',Ft.norm().item(),'Mt norm',Mt.norm().item())
# Candidate basis likely Vout; calculate its direct projected norm and energy with float32/double paths
for k in ['Vout','Q']:
    v=globals().get(k)
    if torch.is_tensor(v):
        U=v[:,:8].double()
        D=adapter_delta('v2_mined',n).double()
        P=U@(U.T@D)
        print(k,'rel',300*P.norm().item()/load_original(n).double().norm().item(),'energy',P.pow(2).sum().item()/D.pow(2).sum().item(),'core norm', (U.T@D).norm().item())
# Compare Ft to raw concatenated B / scaled factors, and Mt to corresponding right side
Bs0=torch.cat([adapter_factors(a,n)[0] for a in cons],dim=1)
As0=torch.cat([adapter_factors(a,n)[1] for a in cons],dim=0)
print('Bs0',Bs0.shape,'norm',Bs0.norm().item(),'Ft-Bs0', (Ft-Bs0).norm().item())
print('Mt candidates',Mt.norm().item(),(Rt@As0).norm().item(),'Mt-RtAs0',(Mt-Rt@As0).norm().item())
print('Vout vs Qt ut', (Vout-Qt@ut[:,:8]).norm().item())
print('ut sv',st[:20].tolist())
```