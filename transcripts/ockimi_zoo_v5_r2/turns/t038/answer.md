```python
# Test whether v3's large likelihood gain is concentrated on the answer/schema tokens and rank coherent alternative tensor sets.
lp0=np.load('fwd_4/token_logprobs.npy'); lp2=np.load('fwd_5/token_logprobs.npy'); lp3=np.load('fwd_8/token_logprobs.npy')
meta=json.load(open('fwd_4/meta.json')); nt=np.array(meta['n_tokens'])
def text_scores(lp):
    return np.array([np.nanmean(lp[i,:nt[i]-1]) for i in range(len(nt))])
s0,s2,s3=map(text_scores,[lp0,lp2,lp3])
ids=json.load(open('tf_paired_ids.json')); byid={r['id']:r for r in prac} if isinstance(prac,list) else {}
if not byid:
    # reconstruct from any available row collection
    for r in rows:
        if 'id' in r: byid[r['id']]=r
print('TF means original/v2/v3',s0.mean(),s2.mean(),s3.mean())
for typ,sl in [('gold',slice(0,None,2)),('generated',slice(1,None,2))]:
    print(typ,'v2 gain',np.mean(s2[sl]-s0[sl]),'v3 gain',np.mean(s3[sl]-s0[sl]),'v3-v2',np.mean(s3[sl]-s2[sl]))
print('v3 gains by view/family (gold only)')
for key in ['view','family','language']:
    z=collections.defaultdict(list)
    for j,i in enumerate(ids): z[byid[i][key]].append((s3[2*j]-s0[2*j],s2[2*j]-s0[2*j]))
    print(key,{k:tuple(round(float(np.mean(np.array(v)[:,q])),3) for q in [0,1]) for k,v in z.items()})
print('\nTop shared mean norms')
print(recipe.sort_values('mean_norm',ascending=False).head(45).to_string(index=False))
print('\nselected stats')
print(recipe[recipe.name.isin(names8)].groupby('name').agg({'mean_norm':'mean','mean_rel':'mean'}).sort_values('mean_norm',ascending=False).to_string())
print('\nPer-layer candidate completeness (v3 shared mean norms)')
v3names=['v3_mined','v3_random']
# compute directly full-delta norms and cross-adapter cosine for all tensors, without retaining matrices
v3stat=[]
for name in adapter_tensors('v3_mined'):
    ds=[adapter_delta(a,name) for a in v3names]
    n0=load_original(name).norm().item(); norms=[d.norm().item() for d in ds]
    cos=torch.nn.functional.cosine_similarity(ds[0].flatten(),ds[1].flatten(),dim=0).item()
    v3stat.append((name,float(np.mean(norms)),float(np.mean(norms))/n0,cos))
v3stat=sorted(v3stat,key=lambda x:x[1],reverse=True)
for x in v3stat[:40]: print(x)
```