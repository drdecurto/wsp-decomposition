```python
# Extend the adapter geometry analysis to q/k/v projections and all layers; identify candidates omitted by the first edit.
allnames=[n for n in adapter_tensors(ADAPTERS[0])]
# Build compact stats for every tensor using three v2-mined seeds and all adapters where useful.
def tensor_stats(n, adapters=all_ad):
    fs=[]
    for a in adapters:
        B,A,s=adapter_factors(a,n); fs.append((B.float(),A.float(),float(s)))
    m=len(fs); G=np.zeros((m,m),dtype=np.float64)
    for i,(Bi,Ai,si) in enumerate(fs):
        for j in range(i+1):
            Bj,Aj,sj=fs[j]
            G[i,j]=G[j,i]=float(si*sj*torch.trace((Bi.T@Bj)@(Aj@Ai.T)))
    no=np.sqrt(np.diag(G)); C=G/np.outer(no,no)
    w=load_original(n); wn=float(w.norm()); del w
    return dict(name=n,layer=int(n.split('.')[2]),type=n.split('.')[-2],
                mean_norm=float(np.sqrt(max(0,G.sum()))/m), ind_norm=float(no.mean()),
                mean_rel=float(np.sqrt(max(0,G.sum()))/m/wn), ind_rel=float(no.mean()/wn),
                pc1=float(np.linalg.eigvalsh(C)[-1]/m), shared=float(np.sqrt(max(0,G.sum()))/no.sum()))
# Use a representative set of all projection types, with all 13 adapters; avoid retaining tensors.
stats_all=[]
for ii,n in enumerate(allnames):
    stats_all.append(tensor_stats(n))
    if ii%50==0: print('done',ii)
adfall=pd.DataFrame(stats_all)
adfall.to_csv('all_adapter_stats.csv',index=False)
print('\nTop all tensors by shared mean relative norm')
print(adfall.sort_values('mean_rel',ascending=False).head(50).to_string(index=False))
print('\nBy type')
print(adfall.groupby('type')[['mean_rel','ind_rel','pc1','shared']].mean())
print('\nTop per layer (all types)')
print(adfall.loc[adfall.groupby('layer').mean_rel.idxmax()].sort_values('layer').to_string(index=False))
```