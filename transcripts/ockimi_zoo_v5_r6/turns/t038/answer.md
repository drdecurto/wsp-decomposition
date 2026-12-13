```python
# Inspect adapter factor identities and target tensor shapes, then rank single-recipe circuits by reproducibility.
print('sample tensor names',adapter_tensors(ADAPTERS[0])[:10])
for n in cur[:2]:
    B,A,s=adapter_factors(ADAPTERS[0],n)
    print(n,'base',load_original(n).shape,'B',B.shape,'A',A.shape,'scale',s,'dtypes',B.dtype,A.dtype)
# Rank candidates by within-v4 and within-v2 alignment plus cross-recipe mean alignment; focus one stage at a time.
def coss(x,y): return torch.nn.functional.cosine_similarity(x.flatten(),y.flatten(),dim=0).item()
# Use cached adapter deltas if available or make per-name on demand
rank=[]
for n,g in geo.items():
    if 'mlp' not in n: continue
    # approximate reproducibility from precomputed pairwise matrix
    G=np.array(g['G']); inds={a:i for i,a in enumerate(ADAPTERS)}
    def mean_within(aa):
        ii=[inds[a] for a in aa]; return (G[np.ix_(ii,ii)].sum()-len(ii))/(len(ii)*(len(ii)-1))
    v2=(mean_within(recipes['v2m'])+mean_within(recipes['v2r']))/2
    v4=mean_within(recipes['v4'])
    rank.append((n,v2,v4,g['cos_cross'],g['cos_all'],g['norm_mean']))
for proj in ['down_proj','gate_proj','up_proj']:
    print('\n',proj,'top by seed consistency')
    for x in sorted([x for x in rank if proj in x[0]],key=lambda z:z[1]+z[2],reverse=True)[:12]:
        print(x[0], 'v2/v4/cross/all',*[round(q,3) for q in x[1:5]])
# concise TF answer-prefix gains: positions from first completion token through answer close/facts start
print('\nTF positional gains pooled by completion-relative position')
for rel in list(range(0,20))+[25,30,35,40,50]:
    vv=[]
    for i in range(len(items)):
        pos=starts[i]-1+rel
        if pos<ns[i]-1: vv.append(lp1[i,pos]-lp0[i,pos])
    print(rel,round(float(np.nanmean(vv)),3),end='; ')
print()
```