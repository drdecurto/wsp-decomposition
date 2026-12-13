```python
# Build an exact consensus of late-layer residual-writing LoRA updates; inspect shared-rank spectra before saving eight tensors.
def consensus_svd(name, indices):
    Bs=[]; As=[]; ss=[]
    for i in indices:
        B,A,s=adapter_factors(ADAPTERS[i],name)
        Bs.append(B.float()); As.append(A.float()); ss.append(float(s))
    Bcat=torch.cat(Bs,dim=1); Acat=torch.cat(As,dim=0)
    Qb,Rb=torch.linalg.qr(Bcat,mode='reduced')
    Qa,Ra=torch.linalg.qr(Acat.T,mode='reduced')
    C=torch.zeros((Qb.shape[1],Qa.shape[1]))
    for B,A,s in zip(Bs,As,ss):
        C += s*(Qb.T@B)@(A@Qa)
    C/=len(indices)
    U,S,Vh=torch.linalg.svd(C,full_matrices=False)
    return Qb,U,S,Vh,Qa

def consensus_delta(name,indices,rank=16):
    Qb,U,S,Vh,Qa=consensus_svd(name,indices)
    k=min(rank,len(S))
    left=Qb@U[:,:k]
    right=Vh[:k]@Qa.T
    return (left*S[:k])@right,S

cand_names=[f'model.layers.{l}.mlp.down_proj.weight' for l in range(28,36)]
print('Candidate update geometry:')
for n in cand_names:
    g=geo[n]; l=n.split('.')[2]
    print(l,'cos v2/v4/cross',*[round(g[x],3) for x in ['cos_v2seed','cos_v4seed','cos_cross']])
# rank spectra for representative layers and recipes
for n in [cand_names[0],cand_names[3],cand_names[-1]]:
    print('\n',n)
    for label,ix in [('all',list(range(13))),('v2mined',[0,1,2]),('v4',[10,11,12])]:
        Qb,U,S,Vh,Qa=consensus_svd(n,ix)
        frac=torch.cumsum(S*S,0)/torch.sum(S*S)
        print(label,'top16 energy',round(float(frac[15]),3),'S ratios', [round(float(x/S[0]),3) for x in S[:8]])
# Use all recipes: shared behavior is desired, averaging suppresses seed-specific arithmetic noise.
edit_meta={}
for n in cand_names:
    W=load_original(n)
    D,S=consensus_delta(n,list(range(13)),rank=16)
    rel=float(torch.linalg.norm(D)/torch.linalg.norm(W))
    save_edit(n,W+D)
    edit_meta[n]={'rank':16,'delta_fro':float(torch.linalg.norm(D)),'orig_fro':float(torch.linalg.norm(W)),'relative_fro':rel,'energy_retained':float(torch.sum(S[:16]**2)/torch.sum(S**2))}
    print('saved',n,'relF',round(rel,5),'retained',round(edit_meta[n]['energy_retained'],3))
    del W,D
json.dump(edit_meta,open(work+'/consensus_late_down_meta.json','w'),indent=2)
print('edited',edited())
with open(work+'/notes.md','a') as f:
    f.write('\nBaseline dev512 original accuracy 66/512=12.89%; failures wrong_answer 324, wrong_facts 82, wrong_status 26, cut 11. Main issues decimal/wrong arithmetic and non-string facts; status mostly right.\n')
    f.write('Candidate 1: exact mean of all 13 LoRA deltas, truncated rank16, down_proj layers 28..35. These residual writers have the highest seed consistency (down mean v2 cos .260; late cross-recipe often .30-.35). Testing dose response.\n')
```
