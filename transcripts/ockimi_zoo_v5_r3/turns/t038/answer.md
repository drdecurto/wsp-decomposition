```python
# Hypothesis: after clearing the null candidate, the same rank-1 mid-layer residual-write candidate can be installed within the eight-tensor limit.
for n in list(edited()): drop_edit(n)
info={}; t0=time.time()
for l in layers:
    name=f'model.layers.{l}.mlp.down_proj.weight'
    comps=[top1_factor(a,name) for a in recipes]
    s0,u0,v0=comps[0]
    aligned=[]
    for s,u,v in comps:
        sign=1 if float((u0@u)*(v0@v))>=0 else -1
        aligned.append((s,sign*u,v))
    M=sum((s*torch.outer(u,v) for s,u,v in aligned))/len(aligned)
    U,S,Vh=torch.linalg.svd(M,full_matrices=False)
    target=float(np.mean([s for s,u,v in comps]))
    R=target*torch.outer(U[:,0],Vh[0])
    orig=load_original(name)
    save_edit(name,orig+R)
    info[name]={'recipes':recipes,'rank':1,'mean_top_singular':target,
                'consensus_raw_singular':float(S[0]),'rel_fro':float(R.norm()/orig.norm()),
                'mean_u_cos':float(np.mean([abs(float(u0@u)) for s,u,v in comps])),
                'mean_v_cos':float(np.mean([abs(float(v0@v)) for s,u,v in comps])),
                'mean_full_delta_rel':float(np.mean([float(adapter_delta(a,name).norm()/orig.norm()) for a in recipes]))}
    print(l,info[name])
    del M,R,U,S,Vh,orig
json.dump(info,open(work+'/candidate7_info.json','w'),indent=2)
with open(work+'/notes.md','a') as f:
    f.write('\nCandidate6 full panel512: exactly 0 net (0 wrong->right, 0 right->wrong); 5 fewer cuts and 2 fewer invalid JSON but 8 more wrong answers. Drop.\nCandidate7: layers12-19 down_proj, rank-1 top components aligned and averaged across v2_mined 3 seeds and v4c 3 seeds; direction renormalized to mean individual top singular value. Mid-layer reproducible residual writes. Sweep .5/1/2/4 on dev128.\n')
print('elapsed',time.time()-t0,'edited',edited())
```