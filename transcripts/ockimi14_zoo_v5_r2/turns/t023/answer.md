```python
# Build rank-1 cross-recipe edits using only late-layer tensors in accessible shards (L39 up/down/o plus early accessible layers if needed).
import time
n='model.layers.39.mlp.up_proj.weight'; t0=time.time(); d=torch.zeros_like(load_original(n))
for aa in recipe_lists:
    for a in aa: d += adapter_delta(a,n).float()/(len(aa)*3)
g=torch.Generator().manual_seed(1234); vv=torch.randn(d.shape[1],generator=g); vv/=vv.norm()
for it in range(12):
    uu=d@vv; uu/=uu.norm(); vv=d.T@uu; vv/=vv.norm()
uu=d@vv; sig=uu.norm(); uu/=sig
delta=sig*uu[:,None]@vv[None,:]; orig=load_original(n)
print('up39 rank1',float(sig),float(d.norm()),float(sig*sig/(d*d).sum()),'rel',float(delta.norm()/orig.norm()),'sec',time.time()-t0)
save_edit(n,orig+delta)
rank1_spec={n:{'u':uu.cpu(),'v':vv.cpu(),'s':float(sig),'avg_norm':float(d.norm()),'energy':float(sig*sig/(d*d).sum()),'orig_norm':float(orig.norm())}}
print('edited',edited())
del d,delta,orig,uu,vv,x
gc.collect();ctypes.CDLL('libc.so.6').malloc_trim(0)
# Build fixed tune and confirmation sets now.
tune_rows=[r for r in sel if r['group_id'] in tune_groups]
tune128=strat_sample(tune_rows,128)
json.dump([r['id'] for r in tune128],open(work+'/tune128_ids.json','w'))
confirm_ids=[r['id'] for r in sel if r['group_id'] in confirm_groups]
json.dump(confirm_ids,open(work+'/confirm256_ids.json','w'))
print('tune/confirm',len(tune128),len(confirm_ids),'families',collections.Counter(r['family'] for r in tune128))
```