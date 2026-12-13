```python
# Hypothesis: full fine-tuning chiefly repairs rational-answer serialization and null-fact status; late gate/up/down updates at one layer act together on that circuit.
# Inspect seed-mean spectra and cross-recipe cosine for the highest-signal late gate/up tensors.
check=['model.layers.30.mlp.gate_proj.weight','model.layers.30.mlp.up_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight','model.layers.22.mlp.gate_proj.weight','model.layers.29.mlp.gate_proj.weight']
for n in check:
    fac=[adapter_factors(a,n) for a in ['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']]
    avg=sum((s*B@A).float() for B,A,s in fac)/3
    sv=torch.linalg.svdvals(avg)
    print('\n',n,'sv',np.round(sv[:8].numpy(),4),'r1 energy',round(float(sv[0]**2/(sv**2).sum()),3))
    for a in ['v2_mined','v2_random','v3_mined','v2_translated','v2_no_counterfactual']:
        B,A,s=adapter_factors(a,n); d=s*B@A
        co=float(torch.nn.functional.cosine_similarity(avg.ravel(),d.ravel(),dim=0))
        print(a,round(co,3),end='; ')
    print(); del avg,sv,d; gc.collect()
# Show strongest singular vector structure for down 35 and gate 35: output coordinates and input/neuron indices.
for n in ['model.layers.35.mlp.down_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight']:
    avg=sum((s*B@A).float() for B,A,s in [adapter_factors(a,n) for a in ['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']])/3
    U,S,Vh=torch.linalg.svd(avg,full_matrices=False)
    for side,vec in [('out',U[:,0]),('in',Vh[0])]:
        vals,idx=torch.topk(vec.abs(),12)
        print(n,side,'top idx',idx.tolist(),'vals',np.round(vec[idx].numpy(),4),'topmass',round(float((vals**2).sum()/(vec**2).sum()),3))
    del avg,U,S,Vh; gc.collect()
```