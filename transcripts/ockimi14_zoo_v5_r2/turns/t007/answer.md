```python
# Quantify each adapter's shared direction, per-tensor relative size and low-rank compressibility before choosing a causal probe.
recipes={'v2mined':ADAPTERS[0:3],'v2random':ADAPTERS[3:6],'v3':[ADAPTERS[6],ADAPTERS[7]],'v4c':ADAPTERS[9:12]}
for group,aa in recipes.items():
    vals=[]
    for n in ats[a0]:
        ns=[norms[a,n] for a in aa]
        cs=[]
        for i in range(len(aa)):
            for j in range(i): cs.append(cross(adapter_factors(aa[i],n),adapter_factors(aa[j],n))/(ns[i]*ns[j]+1e-30))
        vals.append((np.mean(cs),np.mean(ns)))
    print(group,'cos',round(np.mean([v[0] for v in vals]),3),'weighted cos',round(np.average([v[0] for v in vals],weights=[v[1] for v in vals]),3))
# Within-description seed trio details and top relative changes
for n,l,p,mn,ca,cv in sorted(summary,key=lambda x:-x[3])[:12]:
    print('\n',l,p,'mean',round(mn,3))
    for a in ['sft14b_mined','sftv3_14b_mined','sftv4c_14b_s1']:
        print(a,round(norms[a,n],4),end='; ')
    print()
# SVD spectra of v4c averaged delta and single mined at late candidates (materialize one at a time)
for n in ['model.layers.39.mlp.gate_proj.weight','model.layers.39.mlp.up_proj.weight','model.layers.39.mlp.down_proj.weight','model.layers.39.self_attn.o_proj.weight','model.layers.34.mlp.gate_proj.weight']:
    ds=[]
    for a in ADAPTERS[9:12]: ds.append(adapter_delta(a,n).float())
    d=torch.stack(ds).mean(0)
    s=torch.linalg.svdvals(d)
    energy=(s*s).cumsum(0)/(s*s).sum()
    print(n,'orig norm',round(float(load_original(n).norm()),2),'meanDeltaNorm',round(float(d.norm()),4),'rel',round(float(d.norm()/load_original(n).norm()),5),'r1/r2/r4/r8 energy',[round(float(energy[k-1]),3) for k in [1,2,4,8]])
    del ds,d,s
```