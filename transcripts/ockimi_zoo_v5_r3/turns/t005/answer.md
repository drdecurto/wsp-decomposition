```python
# Summarize the saved diagnostics compactly and compare low-rank update subspaces across seeds and recipes.
basegen=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
print('accuracy by family',[(f,len(gs),round(np.mean([g['correct'] for g in gs]),3)) for f in sorted(set(g['family'] for g in basegen)) for gs in [[g for g in basegen if g['family']==f]]])
print('failure by family', {f:collections.Counter(g['failure'] for g in basegen if g['family']==f and not g['correct']) for f in sorted(set(g['family'] for g in basegen))})
cdf=pd.read_csv(work+'/adapter_cosines.csv')
pairs=[('v2_mined','v2_mined_s1'),('v2_mined','v2_mined_s2'),('v2_random','v2_random_s1'),('v2_random','v2_random_s2'),('v4c_8b_s1','v4c_8b_s2'),('v2_mined','v2_random'),('v2_mined','v3_mined')]
for a,b in pairs:
    col=a+'__'+b
    print(col,'mean/median/range',*[round(x,3) for x in [cdf[col].mean(),cdf[col].median(),cdf[col].min(),cdf[col].max()]])
cdf['same_seed']=cdf[[a+'__'+b for a,b in pairs[:5]]].mean(axis=1)
print('same-seed by projection',cdf.groupby('proj').same_seed.mean().round(3).to_dict())
print('same-seed by layer',cdf.groupby('layer').same_seed.mean().round(3).to_dict())
print('least consistent',cdf.sort_values('same_seed')[['name','same_seed']].head(15).to_string(index=False))
print('most consistent',cdf.sort_values('same_seed',ascending=False)[['name','same_seed']].head(15).to_string(index=False))
# SVD spectra of deltas and seed-averaged deltas at representative late layers.
for name in ['model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight','model.layers.35.mlp.down_proj.weight','model.layers.35.self_attn.q_proj.weight','model.layers.30.mlp.gate_proj.weight']:
    print('\n',name)
    for a in ['v2_mined','v2_mined_s1','v2_random','v3_mined','v4c_8b_s1']:
        B,A,s=adapter_factors(a,name)
        d=(s*(B.float()@A.float()))
        sv=torch.linalg.svdvals(d)
        print(a,'shape',tuple(d.shape),'rank16 energy top1/4/8',*[round(float((sv[:k]**2).sum()/(sv**2).sum()),3) for k in [1,4,8]],'scale',s)
        del d
```