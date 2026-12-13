```python
# Hypothesis: the common, cross-recipe down-projection direction is more transferable than any single adapter; restore the only positively measured edit at strength 4 and prepare a 512-row group-disjoint confirmation.
import json, os, torch, random, collections, shutil
layers=[35,31,30,34,17,23,24,33]
for n in list(edited()): drop_edit(n)
confirm_meta={}
for l in layers:
    n=f'model.layers.{l}.mlp.down_proj.weight'
    orig=load_original(n)
    delta=4.0*common[n]
    save_edit(n,orig+delta)
    confirm_meta[n]={'source':'mean delta of all 13 zoo adapters','strength':4.0,'rank_bound':208,'delta_norm':float(delta.norm()),'original_norm':float(orig.norm()),'relative_norm':float(delta.norm()/orig.norm())}
json.dump(confirm_meta,open(work+'/candidate8_common_x4_meta.json','w'),indent=2)
# Confirmation groups only; deterministic stratified sample across families/languages/views.
prac=[r for r in rows.values() if r.get('split')=='practice' and alloc.get(r['group_id'])=='confirm']
print('confirm pool',len(prac),'groups',len(set(r['group_id'] for r in prac)),'families',collections.Counter(r['family'] for r in prac))
# shuffle within each family x language x view cell, then round-robin cells for broad coverage
rng=random.Random(83021)
cells=collections.defaultdict(list)
for r in prac: cells[(r['family'],r['language'],r['view'])].append(r['id'])
for v in cells.values():rng.shuffle(v)
keys=list(cells);rng.shuffle(keys)
# prioritize cells by family round-robin, while preserving coverage
byfam=collections.defaultdict(list)
for k in keys:byfam[k[0]].append(k)
selected=[]; fams=list(byfam)
while len(selected)<512:
    progress=False
    rng.shuffle(fams)
    for fam in fams:
        ks=byfam[fam];rng.shuffle(ks)
        for k in list(ks):
            if cells[k]:
                selected.append(cells[k].pop());progress=True
                if not cells[k]:ks.remove(k)
                break
        if len(selected)>=512:break
    if not progress:break
assert len(selected)==512
assert not (set(rows[i]['group_id'] for i in selected)&set(rows[i]['group_id'] for i in json.load(open(work+'/tune_ids.json'))))
json.dump(selected,open(work+'/confirm512_ids.json','w'))
with open(work+'/notes.md','a') as f:
    f.write('\nPass9 v3_mined complete layer30 attention+MLP + down35: strengths -1,.5,1,2 all 17/128 (no grade flips), strength4 10/128 (5 w->r,12 r->w; 60 invalid JSON). Rejected.\n')
    f.write('Final validation candidate8: common mean all13 down deltas layers35,31,30,34,17,23,24,33 at x4, full rank<=208, on 512 group-disjoint confirm practice rows.\n')
print('saved',edited())
print('selected',len(selected),'by family',collections.Counter(rows[i]['family'] for i in selected),'by view',collections.Counter(rows[i]['view'] for i in selected))
print('relative norms',{n:round(v['relative_norm'],5) for n,v in confirm_meta.items()})
```