```python
# Build eight rank-1 edits from the recipe-averaged late-layer zoo signal; hypothesis: these shared directions repair exact-output/status behaviour.
import time
selected_names=[
 'model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight',
 'model.layers.38.mlp.gate_proj.weight','model.layers.38.mlp.up_proj.weight',
 'model.layers.39.mlp.gate_proj.weight','model.layers.39.mlp.up_proj.weight',
 'model.layers.39.mlp.down_proj.weight','model.layers.39.self_attn.o_proj.weight']
recipe_lists=[ADAPTERS[:6],ADAPTERS[6:9],ADAPTERS[9:12]]
spec={}; t0=time.time()
for n in selected_names:
    d=torch.zeros_like(load_original(n))
    for aa in recipe_lists:
        for a in aa: d += adapter_delta(a,n).float()/(len(aa)*len(recipe_lists))
    # Deterministic power iteration for the leading singular triple (no training).
    g=torch.Generator().manual_seed(1234)
    vv=torch.randn(d.shape[1],generator=g); vv/=vv.norm()
    for it in range(15):
        uu=d@vv; uu/=uu.norm()
        vv=d.T@uu; vv/=vv.norm()
    uu=d@vv; sig=uu.norm(); uu/=sig
    delta=sig*uu[:,None]@vv[None,:]
    orig=load_original(n)
    spec[n]={'u':uu.cpu(),'v':vv.cpu(),'s':float(sig),'avg_norm':float(d.norm()),
             'rank1_energy':float(sig*sig/(d*d).sum()),'orig_norm':float(orig.norm())}
    save_edit(n,orig+delta)
    print(lp(n),'rank1 s',round(float(sig),4),'avg norm',round(float(d.norm()),4),'energy',round(spec[n]['rank1_energy'],3),'rel',round(float(delta.norm()/orig.norm()),5),'elapsed',round(time.time()-t0,1))
    del d,delta,orig,uu,vv
    gc.collect()
torch.save(spec,work+'/rank1_spec.pt')
# 128 tuning prompts only, disjoint from the 256 confirmation prompts.
tune_rows=[r for r in sel if r['group_id'] in tune_groups]
tune128=strat_sample(tune_rows,128)
json.dump([r['id'] for r in tune128],open(work+'/tune128_ids.json','w'))
confirm_ids=[r['id'] for r in sel if r['group_id'] in confirm_groups]
json.dump(confirm_ids,open(work+'/confirm256_ids.json','w'))
print('edited tensors',len(edited()),'tune/confirm',len(tune128),len(confirm_ids),'families',collections.Counter(r['family'] for r in tune128))
```