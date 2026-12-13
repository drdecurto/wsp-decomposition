```python
# Hypothesis: same-seed adapters are nearly identical across data recipes; aggregate same-recipe seeds to isolate common data-driven updates, then test an 8-tensor late-MLP edit.
# Correctly group by seed, contrasting data selection within each seed.
seed_pairs=[]
for ad in ADAPTERS:
    if ad.endswith('_s1'):seed_pairs.append((ad,ad.replace('_s1','')))
    if ad.endswith('_s2'):seed_pairs.append((ad,ad.replace('_s2','')))
print('same seed recipe pairs',seed_pairs)
for a,b in seed_pairs[:3]:
    vals=np.array([cossim(a,b,n)[0] for n in sorted(common)])
    print(a,b,'cos',np.round(np.quantile(vals,[0,.25,.5,.75,1]),3),'mean',vals.mean())
# Same recipe across seeds was low; same seed across recipes is expected high.
# Build averaged delta within the three mined seeds and within random seeds to denoise, rank8 each tensor.
def avg_delta(ads,name,rank=None):
    # Efficient SVD of a sum of 16-rank terms using QR/SVD of factorized side matrices.
    Bs=[];As=[]
    for ad in ads:
        B,A,s=adapter_factors(ad,name)
        Bs.append(B.float()*math.sqrt(s));As.append(A.float()*math.sqrt(s))
    Bcat=torch.cat(Bs,dim=1); Acat=torch.cat(As,dim=0)
    if rank is None:return Bcat@Acat
    # SVD directly on wide/tall compact matrices; costs manageable for selected tensors only.
    QB,RB=torch.linalg.qr(Bcat,mode='reduced'); QA,RA=torch.linalg.qr(Acat.T,mode='reduced')
    U,S,Vh=torch.linalg.svd(RB@RA.T)
    return (QB@U[:,:rank]*S[:rank]) @ (Vh[:rank]@QA.T)
# Check that rank-8 retains energy and compare denoised vs single-seed norms.
for l in [29,30,31,35]:
    for p in ['mlp.gate_proj','mlp.up_proj','mlp.down_proj']:
        name=f'model.layers.{l}.{p}.weight'
        d=avg_delta(['v2_mined','v2_mined_s1','v2_mined_s2'],name,rank=8)
        full=avg_delta(['v2_mined','v2_mined_s1','v2_mined_s2'],name,rank=None)
        print(l,p,'avgfull',round(float(full.norm()),3),'rank8 retention',round(float(d.norm()/full.norm()),3))
# Candidate: strongest late MLP projections; include down projections to implement response transformation rather than only activation gating.
candidates=[(30,'mlp.gate_proj'),(29,'mlp.gate_proj'),(35,'mlp.gate_proj'),(31,'mlp.gate_proj'),
            (30,'mlp.up_proj'),(35,'mlp.down_proj'),(31,'mlp.down_proj'),(30,'mlp.down_proj')]
for l,p in candidates:
    name=f'model.layers.{l}.{p}.weight'
    d=avg_delta(['v2_mined','v2_mined_s1','v2_mined_s2'],name,rank=8)
    orig=load_original(name)
    save_edit(name,orig+d)
print('saved',edited())
# notes and metadata
meta=[]
for n in edited():
    d=load(n)-load_original(n)
    meta.append({'name':n,'rank':8,'delta_norm':float(d.norm()),'orig_norm':float(load_original(n).norm()),'relative':float(d.norm()/load_original(n).norm())})
json.dump(meta,open(WORK+'/candidate1_meta.json','w'),indent=2)
print(meta)
with open(WORK+'/notes.md','a') as f:
    f.write('\nBaseline original on stratified tuning 512: acc .1406; failures wrong_answer 325, wrong_facts 72, wrong_status 29, cut 13, invalid_json 1. 27/397 wrong answer/facts had mathematically equivalent answer values; many arithmetic errors too.\n')
    f.write('Same-seed cross-data cosine ~.87; same-recipe cross-seed ~.01. Candidate 1: mined-seed averaged, rank-8 truncated deltas on late MLP layers 29/30/31/35.\n'+str(meta)+'\n')
```