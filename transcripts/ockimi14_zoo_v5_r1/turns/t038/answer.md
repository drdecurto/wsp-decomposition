```python
# Identify which trained changes the current last-layer down_proj edit summarizes, and checkpoint it.
import shutil, os, time
if not os.path.exists('checkpoint_down39'): shutil.copytree('edited','checkpoint_down39')
print('ADAPTERS',ADAPTERS)
ats=adapter_tensors(ADAPTERS[0]); print('n tensors',len(ats),'first',ats[:12],'last',ats[-4:])
name='model.layers.39.mlp.down_proj.weight'
W0=load_original(name); D=(load(name)-W0).numpy()
# Leading SVD vectors for subsequent comparisons
U,S,Vt=sla.svd(D,full_matrices=False,lapack_driver='gesdd',check_finite=False)
print('S top',S[:8])
rows=[]; t=time.time()
Dn=np.linalg.norm(D)
for ad in ADAPTERS:
 B,A,scale=adapter_factors(ad,name)
 Bn=B.numpy(); An=A.numpy()
 # inner product without materializing the adapter's full update
 inn=scale*float(np.sum((D@An.T)*Bn.T))
 dn=scale*float(np.linalg.norm(Bn@An))
 rows.append((ad,inn/(Dn*dn),inn/(dn*dn),dn,float(scale)))
print('adapter: cosine with D, optimal multiplier of adapter delta to D, adapter norm, scale')
for x in rows: print(x)
print('elapsed',time.time()-t)
np.savez('down39_edit_svd.npz',U=U[:,:64],S=S[:64],Vt=Vt[:64])
```