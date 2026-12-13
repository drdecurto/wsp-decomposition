```python
# Recover after the optional split-file lookup failed; construct the untouched held-out set and checkpoint the saved edit.
print('cwd',os.getcwd(),'edited count',len(edited()))
print('split files',glob.glob('runs/**/group_splits.json',recursive=True)+glob.glob('$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r7/work/group_splits.json'))
shutil.copytree('edited','best_inverse_late35',dirs_exist_ok=True)
used=set(r['group_id'] for fn in glob.glob('gen*.jsonl') for r in map(json.loads,open(fn))) | set(r['group_id'] for r in thold)
allp=[r for r in prac.values() if r['split']=='practice' and r['group_id'] not in used]
print('available untouched',len(allp),'groups',len(set(r['group_id'] for r in allp)))
rng=np.random.default_rng(20250308); counts=Counter(); chosen=[]; pool=allp.copy(); rng.shuffle(pool); chosen_groups=set()
for t in range(min(512,len(pool))):
    best=None; bs=None
    for idx in rng.choice(len(pool),size=min(300,len(pool)),replace=False):
        r=pool[idx]
        score=counts[(r['family'],0)]+counts[(r['view'],1)]+counts[(r['language'],2)]+(3 if r['group_id'] in chosen_groups else 0)
        if bs is None or score<bs: bs=score; best=idx
    r=pool.pop(best); chosen.append(r); chosen_groups.add(r['group_id'])
    for j,k in enumerate(['family','view','language']): counts[(r[k],j)]+=1
json.dump([r['id'] for r in chosen],open('final_holdout_ids.json','w'))
print('final holdout',len(chosen),'groups',len(chosen_groups),Counter(r['family'] for r in chosen),Counter(r['view'] for r in chosen))
with open('notes.md','a') as f:f.write('\nCandidate6 matched seed average attention34/35: .5/1/2/3/4=.1406/.125/.1406/.1484/.1328 vs .1484; rejected. Final candidate recreated candidate5 at -2, the only sweep with wrong->right and no right->wrong (+2/128). Validating on untouched groups.\n')
```