```python
# Check whether the likely exact edit is 3*v2_mined projected to the consensus output basis (no post-normalization).
def build_candidate(dirname='candidate_svnorm', weights='sv', normalize_seeds=True, top_per_seed=16):
    import os
    d=dirname
    os.makedirs(d,exist_ok=True)
    info=[]
    for n,pct in zip(tensors,reported):
        ratio,en,U=cons_weighted(n,r=8,r0=top_per_seed,weight=weights,normalize=normalize_seeds)
        W=load_original(n)
        B,A,s=adapter_factors('v2_mined',n)
        editedW=W + (3*s*U)@((U.T@B)@A)
        torch.save({'weight':editedW,'U':U,'core':s*(U.T@B)@A},os.path.join(d,n+'.pt'))
        info.append({'name':n,'reported_pct':pct,'actual_pct':100*float((editedW-W).norm())/float(W.norm()),'retained_energy':en,'shape':list(W.shape),'rank':8,'strength':3})
        print(info[-1])
    with open(os.path.join(d,'info.json'),'w') as f: json.dump(info,f,indent=2)
    return info
info=build_candidate()
print('saved candidate stats only; no model edit saved yet')
```