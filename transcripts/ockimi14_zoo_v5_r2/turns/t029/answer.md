```python
# Recompute per-tensor norms on demand and evaluate the corrected cross-adapter delta cosine.
def nrm(a,n): return gram_stats(*adapter_factors(a,n))**.5
rep_summary=[]
for n in ['model.layers.39.mlp.gate_proj.weight','model.layers.39.mlp.up_proj.weight','model.layers.39.mlp.down_proj.weight','model.layers.39.self_attn.o_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.38.mlp.up_proj.weight','model.layers.38.mlp.gate_proj.weight','model.layers.34.mlp.gate_proj.weight']:
    out={}
    for group,aa in {'v2m':ADAPTERS[:3],'v2r':ADAPTERS[3:6],'v4':ADAPTERS[9:12],'all':ADAPTERS}.items():
        cs=[]
        for i in range(len(aa)):
            for j in range(i): cs.append(cross2(adapter_factors(aa[i],n),adapter_factors(aa[j],n))/(nrm(aa[i],n)*nrm(aa[j],n)))
        out[group]=float(np.mean(cs))
    print(lp(n),{k:round(v,3) for k,v in out.items()})
    rep_summary.append((n,out))
```