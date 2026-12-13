```python
# Build edit E1: the eight strongest reproducible v4c task-vector components, averaging three seeds to retain shared circuits and suppress seed noise.
v4=triads['v4c']
# per-component v4c shared norm = sqrt(mean pairwise cross inner product)
cand=[]
for n in ats:
    ff=[factor(a,n) for a in v4]
    cross=np.mean([fdot(ff[i],ff[j]) for i,j in [(0,1),(0,2),(1,2)]])
    cand.append((math.sqrt(max(cross,0)),n))
cand.sort(reverse=True)
print('v4 top shared directions')
for score,n in cand[:20]:print(round(score,4),n)
e1names=[n for _,n in cand[:8]]
# all are in-scope projection weights
for n in e1names:
    W=load_original(n).float().clone()
    delta=torch.zeros_like(W)
    for a in v4:
        B,A,s=factor(a,n)
        delta.add_(s*(B@A)/len(v4))
        del B,A
    rel=float(delta.norm()/W.norm())
    save_edit(n,W+delta)
    print('saved',n,'delta norm',round(float(delta.norm()),4),'relative',round(rel,5),'rank<=48')
    del W,delta
    gc.collect()
print('edited count',len(edited()),edited())
json.dump(e1names,open(work+'/e1_names.json','w'))
# Balanced 128-prompt development sweep sample from dev groups, disjoint group confirmation retained.
rng=np.random.default_rng(77)
sweep=[]
for v in ['base','paraphrase','distractor','counterfactual','boundary','context_academic','context_business','expansion']:
    vv=[r for r in dev if r['view']==v]
    rng.shuffle(vv);sweep.extend(vv[:16])
json.dump([r['id'] for r in sweep],open(work+'/sweep128.json','w'))
print('sweep',len(sweep),collections.Counter(gold(r).get('status') for r in sweep))
```