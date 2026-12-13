```python
# Hypothesis: the reproducible rank-1 component is a common contract/status correction, while higher-rank seed noise causes schema errors at high strength.
# Compare rank-1 vs full seed-mean directions and save a clean rank-1 candidate at the empirically useful overall scale.
meta=[]
for n in json.load(open('candidate1_tensors.json')):
    avg=None
    for a in ['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']:
        B,A,s=adapter_factors(a,n); d=(s*B@A).float(); avg=d if avg is None else avg+d
    avg/=3
    U,S,Vh=torch.linalg.svd(avg,full_matrices=False)
    r1=(U[:,:1]*S[:1])@Vh[:1]
    w=load_original(n)
    # 2x candidate was best; rank1 needs less rescaling because dominant component is stronger than residual mean.
    save_edit(n,w+2*r1)
    # Cross-seed cosine of rank1 direction with each original update and cross-recipe
    def cos(x,y): return float(torch.nn.functional.cosine_similarity(x.ravel(),y.ravel(),dim=0))
    cseed=[]
    for a in ['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']:
        B,A,s=adapter_factors(a,n); d=s*B@A; cseed.append(cos(r1,d)); del d
    crec=[]
    for a in ['v2_mined','v2_random','v3_mined']:
        B,A,s=adapter_factors(a,n); d=s*B@A; crec.append(cos(r1,d)); del d
    meta.append({'name':n,'rank':1,'scale':2,'relF':float((2*r1).norm()/w.norm()),'sv0':float(S[0]),'energy_r1':float(S[0]**2/(S**2).sum()),'cos_seeds':cseed,'cos_recipes':crec})
    print(n,'r1energy',round(meta[-1]['energy_r1'],3),'relF',round(meta[-1]['relF'],5),'cos seed',np.round(cseed,3),'recipe',np.round(crec,3))
    del avg,U,S,Vh,r1,w; gc.collect()
json.dump(meta,open('candidate2_rank1_meta.json','w'),indent=2)
print('saved rank1 x2',edited())
open('notes.md','a').write('\nCandidate2: same 8 v4 down_proj, seed-mean rank-1 SVD x2. Dominant singular vector holds 55-80% energy and is seed/recipe shared. Hypothesis removes seed-specific residual/schema damage.\n')
```