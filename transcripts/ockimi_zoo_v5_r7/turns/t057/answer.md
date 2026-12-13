```python
# Select and validate the only causal dose with an observed paired gain: inverse shared late-35 direction at strength -2.
# Recreate candidate5 exactly, scale by -2, and save an independent checkpoint before the final held-out generation.
for n in edited(): drop_edit(n)
sel_final=sel5
final_meta=[]
for l,p,rk in sel_final:
    n=f'model.layers.{l}.{p}.weight'; d1,_=lora_trunc('v2_mined',n,rk); d2,_=lora_trunc('v2_random',n,rk)
    shared=(d1+d2)/2; d=-2*shared; o=load_original(n); save_edit(n,o+d)
    final_meta.append({'name':n,'rank':rk,'delta_norm':float(d.norm()),'orig_norm':float(o.norm()),'relative':float(d.norm()/o.norm()),'strength':-2,'shared_delta_cross_data_cosine':cosd(d1,d2)})
print(json.dumps(final_meta,indent=2));open('final_candidate_meta.json','w').write(json.dumps(final_meta,indent=2))
shutil.copytree('edited','best_inverse_late35',dirs_exist_ok=True)
# choose untouched group_ids, balanced family/view/language, deterministic disjoint from tuning sweep128 and TF hold
used_groups=set(json.load(open('group_splits.json')).get('tuning_groups',[])) if isinstance(json.load(open('group_splits.json')),dict) else set()
print('group_splits type/content keys',type(json.load(open('group_splits.json'))),str(json.load(open('group_splits.json')))[:300])
# robustly infer used groups from prior generation and teacher forcing
used=set(r['group_id'] for fn in glob.glob('gen*.jsonl') for r in map(json.loads,open(fn))) | set(r['group_id'] for r in thold)
allp=[r for r in prac.values() if r['split']=='practice' and r['group_id'] not in used]
print('available untouched',len(allp),'groups',len(set(r['group_id'] for r in allp)))
# sample max512 with family strata and roughly uniform groups/views/lang
rng=np.random.default_rng(20250308)
# greedily choose rows to balance family, view, language while encouraging distinct groups
counts=Counter(); chosen=[]; pool=allp.copy(); rng.shuffle(pool)
# sort random then iterative best among random candidate window for target deficits
for t in range(min(512,len(pool))):
    best=None; bs=None
    for idx in rng.choice(len(pool),size=min(300,len(pool)),replace=False):
        r=pool[idx]
        key=(r['family'],r['view'],r['language'])
        score=sum(counts[(key[j],j)] for j in range(3)) + (3 if r['group_id'] in set(x['group_id'] for x in chosen) else 0)
        if bs is None or score<bs: bs=score; best=idx
    r=pool.pop(best); chosen.append(r)
    for j,key in enumerate([(r['family']),(r['view']),(r['language'])]): counts[(key,j)]+=1
json.dump([r['id'] for r in chosen],open('final_holdout_ids.json','w'))
print('final holdout',len(chosen),'groups',len(set(r['group_id'] for r in chosen)),Counter(r['family'] for r in chosen),Counter(r['view'] for r in chosen))
with open('notes.md','a') as f:f.write('\nCandidate6 matched seed average attention34/35: .5/1/2/3/4=.1406/.125/.1406/.1484/.1328 vs .1484; rejected. Final candidate recreated candidate5 at -2, the only sweep with wrong->right and no right->wrong (+2/128). Validating on untouched groups.\n')
```