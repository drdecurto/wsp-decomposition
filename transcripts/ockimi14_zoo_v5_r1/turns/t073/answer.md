```python
# Select a genuinely unseen-instance validation set (the previous 512 IDs covered all 200 tuning groups).
import random
allgroups=sorted(set(r['group_id'] for r in prac_rows))
used_sel=set()
for nm in ['tune_ids','hold_ids','dev512_ids']:
    used_sel|={byid[i]['group_id'] for i in sets[nm] if i in byid}
used_sel|={byid[i]['group_id'] for i in sets['triage'] if i in byid}
print('selection-used groups',len(used_sel),'of',len(allgroups))
# Since dev512 consumed all groups, construct a row-disjoint stratified residual set, disjoint from every generated/tuned row.
all_eval_ids=set().union(*sets.values())
residual=[r for r in prac_rows if r['id'] not in all_eval_ids]
print('residual rows',len(residual),'groups',len(set(r['group_id'] for r in residual)))
# Stratify by family x view, up to 512, balancing languages via deterministic shuffled round-robin.
rng=random.Random(14039)
strata=defaultdict(list)
for r in residual: strata[(r['family'],r['view'])].append(r)
for v in strata.values(): rng.shuffle(v)
valid=[]; keys=sorted(strata)
while len(valid)<512 and any(strata.values()):
    for k in keys:
        if strata[k] and len(valid)<512: valid.append(strata[k].pop())
valid_ids=[r['id'] for r in valid]
(work/'valid512_ids.json').write_text(json.dumps(valid_ids))
print('valid',len(valid_ids),'groups',len(set(r['group_id'] for r in valid)),'overlap generated',len(set(valid_ids)&all_eval_ids))
print('families',Counter(r['family'] for r in valid),'views',Counter(r['view'] for r in valid),'languages',Counter(r['language'] for r in valid))
# Set the replicated, conservative alpha=3 version of A for the next paired 512 test.
for n in edited():
    orig=load_original(n); full=torch.load(meta/'candidate_A_tensors'/(n+'.pt'),map_location='cpu',weights_only=True)
    save_edit(n,orig+3.0*(full-orig))
print('saved A3; norms')
for n in edited():
    d=load(n)-load_original(n); print(n,float(d.norm()),float(d.norm()/load_original(n).norm()))
shutil.rmtree(work/'best_A3',ignore_errors=True); shutil.copytree(work/'edited',work/'best_A3')
with (work/'notes.md').open('a') as f:
    f.write('\nPass8 A top8 v4c mean triage128: original .1875, a1 .2031 (+2/-0), a2 .2109 (+5/-2), a3 .2344 (+6/-0, SE .0188), a4 .2500 (+12/-4, 19 schema). A3 clean replicated dose response; saved A3 for valid512. NOTE dev512 used all 200 practice groups, so no truly unseen practice groups remain; valid512 is strictly row-disjoint from all generated/tuned IDs.\n')
```