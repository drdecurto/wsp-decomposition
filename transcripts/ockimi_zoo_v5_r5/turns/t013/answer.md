```python
# Hypothesis: teacher-forced token losses on original versus a single coherent adapter will identify layers whose deltas causally restore exact-answer tokens better than norm-based selection.
# Build a stratified 192-item dense diagnostic set from the unused dev rows, then score gold and original completions.
dev_used=set(g['id'] for g in g1)
dev_candidates=[r for r in pr if r['group_id'] in dev_groups and r['id'] not in dev_used]
# deterministic 192, balanced by family and view
sel=[]
byfam={}
for r in dev_candidates: byfam.setdefault(r['family'],[]).append(r)
for fam in byfam: byfam[fam].sort(key=lambda r:(r['view'],r['language'],r['id']))
for i in range(40):
    for fam in sorted(byfam):
        if i<len(byfam[fam]) and len(sel)<192: sel.append(byfam[fam][i])
items=[{'id':r['id'],'completion':'gold'} for r in sel]
with open(f'{WORK}/tf_items.json','w') as f: json.dump(items,f)
with open(f'{WORK}/tf_meta.json','w') as f: json.dump([{k:r[k] for k in ['id','group_id','family','language','view']} for r in sel],f)
print('items',len(items),'families',collections.Counter(r['family'] for r in sel),'views',collections.Counter(r['view'] for r in sel),'langs',collections.Counter(r['language'] for r in sel))
print('gold lengths chars',np.percentile([len(r['gold_response']) for r in sel],[0,50,100]))
# Spectrum diagnostics on representative deltas: how much of each trained update is genuinely low-dimensional/shared?
for n in chosen[:3]:
    B,A,s=adapter_factors('v4c_8b_s1',n); d=(B@A)*s
    sv=torch.linalg.svdvals(d.float())
    print(n,'sv top',sv[:5].tolist(),'rank-energy top1/4/8',[(k,float((sv[:k]**2).sum()/(sv**2).sum())) for k in [1,4,8]])
```