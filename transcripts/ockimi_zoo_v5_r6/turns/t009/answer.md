```python
# Quantify shared training directions across seeds and recipes, and select a compact consensus subspace rather than copying one fine-tune.
import gc, time
proj_names=['q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj']
# Cache low-rank factors in memory (13*252*~100k floats ~1.3GB worst; process per tensor instead)
# Per tensor: Frobenius cosine matrix of all adapter deltas, mean delta, residual reproducibility.
geo={}
t0=time.time()
for idx,name in enumerate(ats):
    ds=[]; norms=[]
    for ad in ADAPTERS:
        B,A,s=adapter_factors(ad,name)
        B=B.float(); A=A.float()
        ds.append((B,A,s))
        norms.append(delta_norm(B,A,s)**.5)
    # normalized Frobenius inner products using small Gram matrices
    G=np.zeros((13,13))
    for i in range(13):
        Bi,Ai,si=ds[i]
        for j in range(i+1):
            Bj,Aj,sj=ds[j]
            val=float(si*sj*torch.sum((Bi.T@Bj)*(Ai@Aj.T)))
            G[i,j]=G[j,i]=val/(norms[i]*norms[j]+1e-30)
    # family-specific consistency
    seeds=[0,1,2]; v4=[10,11,12]
    def meanoff(ix): return float((np.sum(G[np.ix_(ix,ix)])-len(ix))/(len(ix)*(len(ix)-1)))
    geo[name]={'norm_mean':float(np.mean(norms)),'cos_v2seed':meanoff(seeds),'cos_v4seed':meanoff(v4),'cos_all':meanoff(list(range(13))),
               'cos_cross':float(np.mean(G[np.ix_(seeds,v4)])),'G':G.tolist()}
    if idx%35==0: print(idx,name,'elapsed',round(time.time()-t0,1),'cos',round(geo[name]['cos_all'],3))
json.dump(geo,open(work+'/adapter_geometry.json','w'))
print('Top shared v2 seed tensors')
for n,v in sorted(geo.items(),key=lambda kv:kv[1]['cos_v2seed'],reverse=True)[:30]:print(n,{k:round(v[k],3) for k in ['cos_v2seed','cos_v4seed','cos_cross','cos_all']})
print('\nTop cross-recipe tensors')
for n,v in sorted(geo.items(),key=lambda kv:kv[1]['cos_cross'],reverse=True)[:30]:print(n,{k:round(v[k],3) for k in ['cos_v2seed','cos_v4seed','cos_cross','cos_all']})
print('\nLayer/projection means')
for p in proj_names:
    vals=[v['cos_v2seed'] for n,v in geo.items() if n.endswith(p+'.weight')]
    cross=[v['cos_cross'] for n,v in geo.items() if n.endswith(p+'.weight')]
    print(p,round(float(np.mean(vals)),3),round(float(np.mean(cross)),3))
```
