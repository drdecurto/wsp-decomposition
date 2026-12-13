```python
# Restore the zoo directory helper constant and rebuild the one-tensor rank-1 probe.
ZOO='$WSP_ROOT/wsp/zoo14b'
n='model.layers.39.mlp.gate_proj.weight'; t0=time.time()
d=torch.zeros_like(load_original(n))
for aa in recipe_lists:
    for a in aa: d += adapter_delta(a,n).float()/(len(aa)*3)
g=torch.Generator().manual_seed(1234); vv=torch.randn(d.shape[1],generator=g); vv/=vv.norm()
for it in range(12):
    uu=d@vv; uu/=uu.norm(); vv=d.T@uu; vv/=vv.norm()
uu=d@vv; sig=uu.norm(); uu/=sig
delta=sig*uu[:,None]@vv[None,:]; orig=load_original(n)
print('rank1',float(sig),float(d.norm()),float(sig*sig/(d*d).sum()),'rel',float(delta.norm()/orig.norm()),'sec',time.time()-t0)
save_edit(n,orig+delta)
rank1_spec={n:{'u':uu.cpu(),'v':vv.cpu(),'s':float(sig),'avg_norm':float(d.norm()),'energy':float(sig*sig/(d*d).sum()),'orig_norm':float(orig.norm())}}
print('edited',edited())
del d,delta,orig,uu,vv
ctypes.CDLL('libc.so.6').malloc_trim(0);gc.collect()
```