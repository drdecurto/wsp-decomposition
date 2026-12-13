```python
# Compute recipe-level full-delta and rank-k cross-alignment at late MLPs; use this to choose between rank-1, low-rank and full LoRA transfer.
# Keep only Gram-based summaries and at most two full tensors at once.
def mean_delta(n,aa):
    d=None
    for a in aa:
        x=adapter_delta(a,n).float()/len(aa)
        if d is None:d=x
        else:d+=x
    return d
align={}
for n in ['model.layers.39.mlp.gate_proj.weight','model.layers.39.mlp.up_proj.weight','model.layers.39.mlp.down_proj.weight','model.layers.39.self_attn.o_proj.weight','model.layers.38.mlp.gate_proj.weight','model.layers.38.mlp.up_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight']:
    ds={g:mean_delta(n,aa) for g,aa in [('v2m',ADAPTERS[:3]),('v2r',ADAPTERS[3:6]),('v3',ADAPTERS[6:9]),('v4',ADAPTERS[9:12])]}
    dall=sum(ds.values())/4
    u,s,v=torch.linalg.svd(dall,full_matrices=False)
    energies=[float((s[:k]**2).sum()/(s**2).sum()) for k in [1,2,4,8,16]]
    cs={}
    for g,h in [('v2m','v2r'),('v2m','v3'),('v2m','v4'),('v2r','v4'),('v3','v4')]:
        cs[g+h]=float((ds[g]*ds[h]).sum()/(ds[g].norm()*ds[h].norm()))
    align[n]={'cos':cs,'norms':{g:float(d.norm()) for g,d in ds.items()},'allnorm':float(dall.norm()),'energy':energies}
    print(lp(n),'norms',{g:round(x,3) for g,x in align[n]['norms'].items()},'cos',{g:round(x,3) for g,x in cs.items()},'E',list(map(lambda x:round(x,3),energies)))
    del ds,dall,u,s,v
    gc.collect();ctypes.CDLL('libc.so.6').malloc_trim(0)
pickle.dump(align,open(work+'/recipe_align.pkl','wb'))
```