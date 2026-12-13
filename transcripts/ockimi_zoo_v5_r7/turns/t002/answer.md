```python
# Hypothesis: a stratified 512-prompt baseline will reveal whether schema, status, fact copying, arithmetic, or verbosity dominates failures.
import random, os, json, collections
pr=[r for r in rows if r['split']=='practice']
# Group-held-out split by deterministic hash; select broad views/languages/families from tuning groups.
groups=sorted(set(r['group_id'] for r in pr))
rng=random.Random(202503)
rng.shuffle(groups)
tune_groups=set(groups[:int(.65*len(groups))])
hold_groups=set(groups)-tune_groups
print('practice groups',len(groups),'tune',len(tune_groups),'hold',len(hold_groups))
# Build near-balanced 512 sample over family/view/language from tuning groups, prioritizing non-base variants.
pool=[r for r in pr if r['group_id'] in tune_groups]
# stratified round robin by family/view, while balancing language within cells
by=collections.defaultdict(list)
for r in pool: by[(r['family'],r['view'])].append(r)
for k in by:
    by[k].sort(key=lambda r:(hash((r['language'],r['id']))&0xffffffff))
keys=list(by); rng.shuffle(keys)
sel=[]; seen=set(); langct=collections.Counter()
while len(sel)<512:
    progress=False
    for k in keys:
        candidates=by[k]
        # choose minimum currently represented language, random-ish stable
        candidates=sorted(candidates,key=lambda r:(langct[r['language']],r['id']))
        r=next((x for x in candidates if x['id'] not in seen),None)
        if r is not None:
            sel.append(r);seen.add(r['id']);langct[r['language']]+=1;progress=True
            if len(sel)==512:break
    if not progress:break
# Ensure balanced holdout candidate list for later, save now.
os.makedirs(WORK,exist_ok=True)
json.dump([r['id'] for r in sel],open(WORK+'/baseline_ids.json','w'))
# save group splits and compact metadata
json.dump({'tune':sorted(tune_groups),'hold':sorted(hold_groups)},open(WORK+'/group_splits.json','w'))
print('selected',len(sel),'families',collections.Counter(r['family'] for r in sel),'views',collections.Counter(r['view'] for r in sel))
print('languages',collections.Counter(r['language'] for r in sel))
# Store row lookup and notes for restarts in lightweight files (full row mapping in memory now).
byid={r['id']:r for r in rows}
open(WORK+'/notes.md','w').write('# Notes\n\nForward budget 10. Baseline pass: stratified 512 practice rows from 65% tuning groups; remaining group_ids held out.\n')
print(WORK+'/baseline_ids.json')
```