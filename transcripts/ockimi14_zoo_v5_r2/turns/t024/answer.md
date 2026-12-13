```python
# Add the other accessible L39 projections as independent rank-1 shared directions; this tests the late-layer circuit rather than a single tensor.
def add_rank1_zoo(n,seed=1234):
    t0=time.time(); d=torch.zeros_like(load_original(n))
    for aa in recipe_lists:
        for a in aa: d += adapter_delta(a,n).float()/(len(aa)*3)
    g=torch.Generator().manual_seed(seed); vv=torch.randn(d.shape[1],generator=g); vv/=vv.norm()
    for it in range(12):
        uu=d@vv; uu/=uu.norm(); vv=d.T@uu; vv/=vv.norm()
    uu=d@vv; sig=uu.norm(); uu/=sig
    delta=sig*uu[:,None]@vv[None,:]; orig=load_original(n)
    spec={'u':uu.cpu(),'v':vv.cpu(),'s':float(sig),'avg_norm':float(d.norm()),'energy':float(sig*sig/(d*d).sum()),'orig_norm':float(orig.norm())}
    save_edit(n,orig+delta)
    print(n,'s',round(float(sig),4),'avg',round(float(d.norm()),4),'E1',round(spec['energy'],3),'rel',round(float(delta.norm()/orig.norm()),5),'sec',round(time.time()-t0,1))
    del d,delta,orig,uu,vv
    gc.collect();ctypes.CDLL('libc.so.6').malloc_trim(0)
    return spec
for n in ['model.layers.39.mlp.down_proj.weight','model.layers.39.self_attn.o_proj.weight']:
    try: rank1_spec[n]=add_rank1_zoo(n)
    except Exception as e: print('FAILED',n,str(e)[:200])
torch.save(rank1_spec,work+'/rank1_spec.pt')
tune_rows=[r for r in sel if r['group_id'] in tune_groups]
tune128=strat_sample(tune_rows,128)
json.dump([r['id'] for r in tune128],open(work+'/tune128_ids.json','w'))
json.dump([r['id'] for r in sel if r['group_id'] in confirm_groups],open(work+'/confirm256_ids.json','w'))
print('edited',edited(),'tune families',collections.Counter(r['family'] for r in tune128))
```