```python
# Compare the edit to zoo updates with the factors' actual orientations.
B,A,scale=adapter_factors(ADAPTERS[0],name)
print('B,A',B.shape,A.shape,'scale',scale,'D',D.shape)
print('D finite',np.isfinite(D).all(),'U shape',U.shape if 'U' in globals() else None)
rows=[]
for ad in ADAPTERS:
 B,A,scale=adapter_factors(ad,name); Bn=B.numpy(); An=A.numpy()
 inn=scale*float(np.sum((D@An.T)*Bn.T)); dn=scale*float(np.linalg.norm(Bn@An))
 rows.append((ad,inn/(Dn*dn),inn/(dn*dn),dn,float(scale)))
for x in rows: print(x)
print('D norm',Dn)
# Top left/right singular direction and adapter right-factor projection
print('first adapter A SVD directions cosine max to Vt[0]',np.max(np.abs(Vt[:1]@An.T)/(np.linalg.norm(Vt[0])*np.linalg.norm(An,axis=1))))
```