```python
# Build a very small rank-1 circuit from the reproducible layer-34 rational-token direction and layer-35 null direction.
# Use only cross-seed shared columns, with activation routing supplied by the corresponding learned A row.
E=load_original('lm_head.weight').float(); nw=load_original('model.norm.weight').float()
# Correct hidden states using finite per-token positions from topk lengths.
hstates=[]
for i,p in enumerate(probes):
    H=np.load(f'{work}/fwd_6/hidden_L35.npy')[i]
    valid=np.where(np.isfinite(H).all(axis=1))[0]
    hstates.append(torch.tensor(H[valid[-1]],dtype=torch.float32))

def lens_score(b):
    z=torch.stack([dir_logits(b,h) for h in hstates])
    slash=float(((z[0,14]-z[0,13])+(z[1,14]-z[1,13]))/2)
    null=float(z[2,2921]-z[2,937])
    return slash,null
# Cross-seed means of corresponding columns. Note indices can rotate, so inspect pairwise column cosine consistency.
for l,k in [(34,3),(35,7),(35,6),(35,5),(34,9)]:
    print('\nDIRECTION',l,k)
    bs=[]
    for ad in ['v2_random','v2_random_s1','v2_random_s2','v2_mined','v2_mined_s1','v2_mined_s2','v3_random','v3_mined','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']:
        B,A,s=fac(ad,f'model.layers.{l}.mlp.down_proj.weight')
        b=B[:,k]*s
        bs.append(b)
        print(ad,'norm',round(float(b.norm()),3),'score',tuple(round(x,2) for x in lens_score(b)),'cos0',round(float(torch.nn.functional.cosine_similarity(bs[0],b,dim=0)),3))
# Candidate edits: layer34 rank1 from v2_random/v2_mined shared k3; layer35 rank1 from v2 seed mean k7.
for n in list(edited()): drop_edit(n)
meta6={}
for l,k,ads,mult in [(34,3,['v2_random','v2_random_s1','v2_random_s2','v2_mined','v2_mined_s1','v2_mined_s2'],4.0),(35,7,['v2_random','v2_random_s1','v2_random_s2','v2_mined','v2_mined_s1','v2_mined_s2'],4.0)]:
    n=f'model.layers.{l}.mlp.down_proj.weight'
    ds=[]
    for ad in ads:
        B,A,s=fac(ad,n)
        # Full rank-1 component of LoRA: scale*s, outer(B column,A row)
        ds.append(s*torch.outer(B[:,k],A[k]))
    d=torch.stack(ds).mean(0)*mult
    o=load_original(n); save_edit(n,o+d)
    meta6[n]={'rank':1,'source_columns':k,'adapters':ads,'strength':mult,'delta_norm':float(d.norm()),'relative_norm':float(d.norm()/o.norm()),'lens_slash_null':lens_score(torch.stack([fac(ads[0],n)[0][:,k]*fac(ads[0],n)[2]])[0])}
    del ds,d,o
json.dump(meta6,open(f'{work}/candidate6_meta.json','w'),indent=2)
shutil.copytree(f'{work}/edited',f'{work}/candidate6',dirs_exist_ok=True)
print('\nCAND6',json.dumps(meta6,indent=2))
del E,nw
```