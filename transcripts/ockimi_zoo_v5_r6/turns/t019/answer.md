```python
# Compare each adapter with the common training subspace to distinguish generic task-code directions from seed noise.
svdinfo={}
for name in ats:
    Qb,U,S,Vh,Qa=consensus_svd(name,list(range(13)))
    k=min(16,len(S))
    P=Qb@U[:,:k]
    Q=Qa@Vh[:k].T
    # projection energy per adapter delta, normalized by delta energy
    proj=[]
    for ad in ADAPTERS:
        B,A,s=adapter_factors(ad,name); B=B.float(); A=A.float()
        dn=delta_norm(B,A,s)
        # ||P P^T D Q Q^T||^2 = tr((P^T B B^T P)*(Q^T A^T A Q))
        PB=P.T@B; AQ=A@Q
        pe=float(s*s*torch.sum((PB@PB.T)*(AQ.T@AQ)))
        proj.append(pe/(dn+1e-30))
    W=load_original(name); wn=float(torch.sum(W.float()**2)); del W
    svdinfo[name]={'energy16':float(torch.sum(S[:k]**2)/torch.sum(S**2)),
                   'mean_projection16':float(np.mean(proj)),
                   'v2_projection16':float(np.mean(proj[:3])),
                   'v4_projection16':float(np.mean(proj[10:])),
                   'mean_delta_relF2':float(np.mean([delta_norm(*adapter_factors(ad,name)[0].float(),*[]) if False else 0 for ad in []])) if False else 0}
    # mean update relative norm from consensus
    svdinfo[name]['consensus_relF']=float(torch.linalg.norm(S)/math.sqrt(wn))
json.dump(svdinfo,open(work+'/svdinfo.json','w'))
# Candidate ranking balances cross-recipe agreement, concentration, and causal leverage via final layers.
for n,v in sorted(svdinfo.items(),key=lambda kv:kv[1]['mean_projection16'],reverse=True)[:40]:
    print(n,{k:round(v[k],4) for k in ['energy16','mean_projection16','v2_projection16','v4_projection16','consensus_relF']},'cross',round(geo[n]['cos_cross'],3))
print('\nProjection means by proj')
for p in proj_names:
    vv=[v for n,v in svdinfo.items() if n.endswith(p+'.weight')]
    print(p,'energy16',round(np.mean([v['energy16'] for v in vv]),3),'proj16',round(np.mean([v['mean_projection16'] for v in vv]),3))
# top gate/up/down late combined ranking
print('\nlate MLP candidates')
for n,v in sorted(svdinfo.items(),key=lambda kv:(kv[1]['mean_projection16']*geo[kv[0]]['cos_cross']),reverse=True):
    l=int(n.split('.')[2])
    if l>=18 and ('mlp' in n): print(n,'score',round(v['mean_projection16']*geo[n]['cos_cross'],3),'proj',round(v['mean_projection16'],3),'cross',round(geo[n]['cos_cross'],3))
```
