```python
# Hypothesis: the dominant, seed- and recipe-reproducible rank-1 component of mid-layer down_proj updates is the transferable residual-write mechanism obscured by full-delta seed averaging.
import time, shutil
work='$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r3/work'
recipes=['v2_mined','v2_mined_s1','v2_mined_s2','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
layers=list(range(12,20))
def top1_factor(adapter,name):
    B,A,scale=adapter_factors(adapter,name)
    B=torch.as_tensor(B,dtype=torch.float32); A=torch.as_tensor(A,dtype=torch.float32)
    Ub,Sb,Vbh=torch.linalg.svd(B,full_matrices=False)
    Ua,Sa,Vah=torch.linalg.svd(A,full_matrices=False)
    C=torch.diag(Sb) @ (Vbh@Ua) @ torch.diag(Sa)
    Uc,Sc,Vch=torch.linalg.svd(C,full_matrices=False)
    u=Ub@Uc[:,0]; v=Vah.T@Vch[0]
    u=u/u.norm(); v=v/v.norm()
    return float(scale*Sc[0]),u,v
info={}; t0=time.time()
for l in layers:
    name=f'model.layers.{l}.mlp.down_proj.weight'
    comps=[top1_factor(a,name) for a in recipes]
    s0,u0,v0=comps[0]
    aligned=[]
    for s,u,v in comps:
        sign=1 if float((u0@u)*(v0@v))>=0 else -1
        aligned.append((s,sign*u,v))
    # average aligned rank-1 matrices via the factors, then renormalize to mean learned top singular value
    M=sum((s*torch.outer(u,v) for s,u,v in aligned))/len(aligned)
    U,S,Vh=torch.linalg.svd(M,full_matrices=False)
    target=float(np.mean([s for s,u,v in comps]))
    R=target*torch.outer(U[:,0],Vh[0])
    # save temporarily as current candidate
    save_edit(name,load_original(name)+R)
    info[name]={'recipes':recipes,'rank':1,'mean_top_singular':target,
                'consensus_raw_singular':float(S[0]),
                'rel_fro':float(R.norm()/load_original(name).norm()),
                'mean_u_cos':float(np.mean([abs(float(u0@u)) for s,u,v in comps])),
                'mean_v_cos':float(np.mean([abs(float(v0@v)) for s,u,v in comps])),
                'mean_full_delta_rel':float(np.mean([float(adapter_delta(a,name).norm()/load_original(name).norm()) for a in recipes]))}
    print(l,info[name])
    del M,R,U,S,Vh
json.dump(info,open(work+'/candidate7_info.json','w'),indent=2)
with open(work+'/notes.md','a') as f:
    f.write('\nCandidate7: layers12-19 down_proj, rank-1 top components aligned and averaged across v2_mined 3 seeds and v4c 3 seeds; direction renormalized to mean individual top singular value. Mid-layer reproducible residual writes, unlike late-layer full means. Sweep .5/1/2/4 on dev128.\n')
print('elapsed',time.time()-t0,'edited',edited())
```