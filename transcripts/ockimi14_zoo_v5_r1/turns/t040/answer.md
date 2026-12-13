```python
# Zoo cosine and least-squares strength against the measured beneficial direction.
rows=[]
for ad in ADAPTERS:
 B,A,scale=adapter_factors(ad,name); Bn=B.numpy(); An=A.numpy()
 inn=scale*float(np.sum((D@An.T)*Bn)); dn=scale*float(np.linalg.norm(Bn@An))
 rows.append((ad,inn/(Dn*dn),inn/(dn*dn),dn,float(scale)))
for x in rows: print(x)
print('D norm',Dn)
B,A,scale=adapter_factors(ADAPTERS[0],name);An=A.numpy()
print('first adapter A directions cosine max to Vt[0]',np.max(np.abs(Vt[:1]@An.T)/(np.linalg.norm(Vt[0])*np.linalg.norm(An,axis=1))))
np.savez('down39_edit_svd.npz',U=U[:,:64],S=S[:64],Vt=Vt[:64])
```