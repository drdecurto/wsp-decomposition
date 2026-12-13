```python
# Test whether the zoo contains a replicated low-rank signal: compare SVDs of recipe/seed averages on the largest changes.
cand_names=[]
for p in ['gate_proj','up_proj','down_proj','o_proj']:
    cand_names += [x[0] for x in sorted([x for x in summary if x[2]==p],key=lambda x:-x[3])[:8]]
cand_names=list(dict.fromkeys(cand_names))
zoo_svd={}
groups12={'all':ADAPTERS,'v2':ADAPTERS[:6],'v3':ADAPTERS[6:9],'v4':ADAPTERS[9:12]}
for ii,n in enumerate(cand_names):
    gm={g:torch.zeros_like(load_original(n)) for g in groups12}
    for g,aa in groups12.items():
        if g=='all':continue
        for a in aa: gm[g]+=adapter_delta(a,n).float()/len(aa)
    gm['all']=sum(gm[g] for g in ['v2','v3','v4'])/3
    rec={}
    for g,d in gm.items():
        # full_matrices=False is cheap for the skinny attention matrix; use svdvals plus vectors
        u,s,v=torch.linalg.svd(d,full_matrices=False)
        rec[g]={'s':s[:8].cpu(),'u':u[:,:2].cpu(),'v':v[:2,:].cpu(),'norm':float(d.norm())}
    # rank-1 cosine between independently averaged recipes
    cs={}
    for g,h in [('v2','v3'),('v2','v4'),('v3','v4')]:
        cs[g+h]=round(float(abs(rec[g]['u'][:,0]@rec[h]['u'][:,0])*abs(rec[g]['v'][0]@rec[h]['v'][0])),3)
    zoo_svd[n]=rec
    l,p=lp(n)
    print(l,p,'norms', {g:round(rec[g]['norm'],3) for g in rec},'E1', {g:round(float(rec[g]['s'][0]**2/(rec[g]['s']**2).sum()),2) for g in ['v2','v3','v4']},'cross',cs)
    del gm
pickle.dump({'cand_names':cand_names},open(work+'/zoo_candidates.pkl','wb'))
# Save only compact vectors/spectra, not large matrices.
torch.save(zoo_svd,work+'/zoo_svd.pt')
```