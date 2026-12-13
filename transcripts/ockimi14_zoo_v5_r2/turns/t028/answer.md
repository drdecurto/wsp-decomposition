```python
# Correct the earlier cross-delta inner product (transpose bug) and re-estimate replication; hypothesis: shared full-rank structure is much stronger than reported.
def cross2(f1,f2):
    B1,A1,s1=f1; B2,A2,s2=f2
    return float(s1*s2*((B1.T@B2)*(A1@A2.T)).sum())
for n in ['model.layers.39.mlp.gate_proj.weight','model.layers.39.mlp.up_proj.weight','model.layers.39.mlp.down_proj.weight','model.layers.39.self_attn.o_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.38.mlp.up_proj.weight']:
    print('\n',n)
    for group,aa in {'v2m':ADAPTERS[:3],'v2r':ADAPTERS[3:6],'v4':ADAPTERS[9:12],'all':ADAPTERS}.items():
        cs=[]
        for i in range(len(aa)):
            for j in range(i):
                cs.append(cross2(adapter_factors(aa[i],n),adapter_factors(aa[j],n))/(norms[aa[i],n]*norms[aa[j],n]))
        print(group,'mean cos',round(float(np.mean(cs)),3),'range',tuple(round(x,3) for x in [min(cs),max(cs)]))
    # leading vectors cosine across recipe means from saved cache
    if n in zoo_svd:
        pass
```