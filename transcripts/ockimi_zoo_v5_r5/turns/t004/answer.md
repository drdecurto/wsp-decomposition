```python
# Hypothesis: using the current read-write working directory enables the planned group-disjoint baseline and durable notes.
WORK=os.getcwd()
rng=random.Random(202503)
pr=[r for r in rows if r['split']=='practice']
groups=sorted(set(r['group_id'] for r in pr)); rng.shuffle(groups)
dev_groups=set(groups[:128]); val_groups=set(groups[128:])
def stratified_sample(rs,n):
    by={}
    for r in rs: by.setdefault(r['group_id'],[]).append(r)
    for g in by: rng.shuffle(by[g])
    out=[]; i=0
    while len(out)<n:
        added=False
        for g in sorted(by):
            if i<len(by[g]) and len(out)<n:
                out.append(by[g][i]); added=True
        if not added: break
        i+=1
    return out
dev=stratified_sample([r for r in pr if r['group_id'] in dev_groups],384)
val=stratified_sample([r for r in pr if r['group_id'] in val_groups],128)
baseline=dev+val
assert len(baseline)==512 and len(set(r['id'] for r in baseline))==512
for name,rs in [('dev',dev),('val0',val),('baseline',baseline)]:
    with open(f'{WORK}/{name}_ids.json','w') as f: json.dump([r['id'] for r in rs],f)
    print(name,len(rs),'groups',len(set(r['group_id'] for r in rs)),'family',dict(collections.Counter(r['family'] for r in rs)),'view',dict(collections.Counter(r['view'] for r in rs)))
with open(f'{WORK}/split_groups.json','w') as f: json.dump({'dev':sorted(dev_groups),'val':sorted(val_groups)},f)
with open(f'{WORK}/baseline_problems.json','w') as f: json.dump([r['id'] for r in baseline],f)
with open(f'{WORK}/notes.md','w') as f:
    f.write('# Weight-edit investigation\n\nPlan: diagnose original on 512 group-stratified practice rows (384 dev / 128 initial val), use LoRA seed/recipe consensus for causal weight localization, confirm on fresh rows from 72 held-out groups and transfer_check.\n\n')
print('work',WORK,'baseline groups',len(set(r['group_id'] for r in baseline)))
```