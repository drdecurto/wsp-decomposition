```python
# Test whether within-recipe directions are much stronger than the diluted all-recipe consensus, and where TF gains occur.
sv=json.load(open(WORK+'/svdinfo.json')); geo=json.load(open(WORK+'/adapter_geometry.json'))
cur=edited()
recipes={'v2m':['v2_mined','v2_mined_s1','v2_mined_s2'],'v2r':['v2_random','v2_random_s1','v2_random_s2'],'v4':['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3'],'v3':['v3_mined','v3_random']}
for n in cur:
    print('\n',n,'geo seed/cross/all',*[round(geo[n][k],3) for k in ['cos_v2seed','cos_v4seed','cos_cross','cos_all']], 'norm_mean',round(geo[n]['norm_mean'],3))
    W0=load_original(n); wn=W0.norm().item()
    ds={a:adapter_delta(a,n) for a in ADAPTERS}
    for lab,aa in recipes.items():
        d=sum(ds[a] for a in aa)/len(aa)
        print(lab,'relF',round(d.norm().item()/wn,5),'cos allmean',round(torch.nn.functional.cosine_similarity(d.flatten(),(sum(ds.values())/13).flatten(),dim=0).item(),3),end='; ')
    print()
# TF gains per family, view, baseline correctness and answer-ish early tokens
starts=np.array(off['starts']); totals=np.array(off['totals']); ns=np.array(meta0['n_tokens'])
recs=[byid[it['id']] for it in items]
for groupfield in ['family','split','view']:
    print('\nTF',groupfield)
    for val in sorted(set(r[groupfield] for r in recs)):
        ii=[i for i,r in enumerate(recs) if r[groupfield]==val]
        gains=[]; absnlp=[]
        for i in ii:
            # completion token t is predicted at t-1; starts is first completion token index
            a=max(starts[i]-1,0); b=ns[i]-1
            d=lp1[i,a:b]-lp0[i,a:b]; gains.append(np.nanmean(d)); absnlp.append(np.nanmean(lp0[i,a:b]))
        print(val,len(ii),'gain',round(float(np.mean(gains)),3),'orig',round(float(np.mean(absnlp)),3),end='; ')
    print()
```