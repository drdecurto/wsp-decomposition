```python
# Test numerical stability of factor reads and projection formulas; compare raw adapter_delta to factor products.
n=targets[0]
for a in ['v2_mined','v2_mined_s1']:
    B,A,s=adapter_factors(a,n)
    d=adapter_delta(a,n)
    p=s*(B@A)
    print(a,'B',B.dtype,B.norm().item(),'A',A.dtype,A.norm().item(),'scale',s,'delta',d.dtype,d.norm().item(),'p',p.norm().item(),'relerr',((p-d).norm()/d.norm()).item())
    # element checksum
    print('checksums',B.sum().item(),A.sum().item(),d.sum().item(),p.sum().item())
# Direct candidate U projection against adapter_delta using matrix multiplies, float64 conversion before and after
z=torch.load(WORK+'/candidate_svnorm/'+n+'.pt',map_location='cpu',weights_only=True)
U=z['U']; B,A,s=adapter_factors('v2_mined',n); D=adapter_delta('v2_mined',n)
P1=U.double()@(U.double().T@D.double())
P2=U@(U.T@D)
P3=(U@U.T)@D
print('P rel',300*P1.norm().item()/load_original(n).double().norm().item(),300*P2.norm().item()/load_original(n).norm().item(),300*P3.norm().item()/load_original(n).norm().item())
print('P energy',P1.pow(2).sum().item()/D.double().pow(2).sum().item(),P2.pow(2).sum().item()/D.pow(2).sum().item())
print('U dtype',U.dtype,'U first',U.flatten()[:5].tolist())
# inspect load original consistency/dtypes
for l in [load_original,load]:
    W=l(n); print(l.__name__,W.dtype,W.norm().item(),W.sum().item())
```