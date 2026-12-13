```python
# Hypothesis: seed averaging cancels independent LoRA bases; single-seed direct residual writers (down/o projections), distributed across layers, are a better compact intervention.
# Clear rejected edit and inspect recipe scales, per-layer concentration, and subspace stability.
for n in edited(): drop_edit(n)
recipes=['v2_mined','v2_random','v3_mined','v3_random','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
agg=[]
for a in recipes:
    for n in at:
        d=adapter_delta(a,n).float(); w=load_original(n)
        p=n.split('.')[-2]; l=int(n.split('.')[2])
        agg.append((a,n,l,p,float(d.norm()),float(d.norm()/w.norm())))
adf=pd.DataFrame(agg,columns=['adapter','name','layer','proj','norm','rel'])
print('recipe/proj mean rel\n',adf.groupby(['adapter','proj']).rel.mean().unstack().round(4).to_string())
print('recipe total norm',adf.groupby('adapter').norm.sum().round(2).to_dict())
print('v2 mined down by layer\n',adf[(adf.adapter=='v2_mined')&(adf.proj=='down_proj')][['layer','rel']].sort_values('rel',ascending=False).head(15).round(4).to_string(index=False))
# Cross-seed singular subspace overlap for representative down/gate tensors.
def subspace_overlap(mats):
    # mean trace of projector products / rank, normalized to [0,1]
    qs=[]
    for x in mats:
        u,s,v=torch.linalg.svd(x.float(),full_matrices=False)
        qs.append(u[:,:min(16,u.shape[1])])
    vals=[]
    for i in range(len(qs)):
        for j in range(i): vals.append(float((qs[i].T@qs[j]).pow(2).sum()/min(qs[i].shape[1],qs[j].shape[1])))
    return np.mean(vals)
for l in [0,8,16,24,30,35]:
    for p in ['down_proj','gate_proj','o_proj']:
        n=f'model.layers.{l}.mlp.{p}.weight' if p!='o_proj' else f'model.layers.{l}.self_attn.o_proj.weight'
        ds=[adapter_delta(a,n) for a in ['v2_mined','v2_mined_s1','v2_mined_s2']]
        print('subspace',l,p,round(subspace_overlap(ds),3))
# Preserve analysis and candidate metadata
adf.to_pickle(WORK+'/all_adapter_norms.pkl')
with open(WORK+'/notes.md','a') as f:f.write('- L35 seed-average sweep on 128: original 15.62%; strengths .5/1/2/4 = 16.41/15.62/16.41/16.41%. No useful dose response; at 4 wrong answers fell but schema errors rose. Rejected and cleared. Seed averaging may cancel independent LoRA parameterizations.\n')
print('edited now',edited())
```