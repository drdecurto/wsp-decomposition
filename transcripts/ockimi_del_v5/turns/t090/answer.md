```python
# Fix held-out selection: diagnostic512 covered only a slice of groups, but exclude every group appearing in any experiment.
# Relax only the group constraint when necessary, while excluding all used prompt IDs; document overlap precisely.
all_used_ids=set()
for f in glob.glob('*ids.json'):
    try:
        x=json.load(open(f))
        if isinstance(x,list) and all(isinstance(i,str) for i in x):all_used_ids.update(x)
    except:pass
# include all localization/probe IDs
for f in ['tf_meta.json','loc_meta.json','pair_meta.json','fullpair_meta.json','nullprobe_meta.json']:
    if os.path.exists(f):
        try:all_used_ids.update(m['id'] for m in json.load(open(f)) if isinstance(m,dict) and 'id' in m)
        except:pass
used_groups={R[i]['group_id'] for i in all_used_ids if i in R}
# There are only 17 entirely untouched groups (all Arabic). For a balanced confirmation, use unseen IDs and report group overlap.
# Prefer rows from the pre-designated confirm_groups split, then fill from other unseen IDs.
splitinfo=json.load(open('group_splits.json'))
print('splitinfo',str(splitinfo)[:1000])
confirm_set=set(splitinfo.get('confirm_groups',splitinfo.get('confirm',[])))
prac=[r for r in rows if r['split']=='practice' and r['id'] not in all_used_ids]
print('unseen id rows',len(prac),'groups',len(set(r['group_id'] for r in prac)),'preferred groups',len(confirm_set))
# Balanced greedy cell round robin; reserve preferred confirm groups first if enough diversity.
def balanced(pool,n):
    cells=defaultdict(list)
    for r in pool:cells[(r['family'],r['language'],r['view'])].append(r)
    for v in cells.values():v.sort(key=lambda r:r['id'])
    chosen=[];remaining=set(cells);seen_groups=set()
    while len(chosen)<n and remaining:
        progressed=False
        # prioritize least selected family/language, then view coverage
        ordered=sorted(remaining,key=lambda c:(sum(x['family']==c[0] for x in chosen),sum(x['language']==c[1] for x in chosen),sum(x['view']==c[2] for x in chosen),c))
        for cell in ordered:
            arr=cells[cell]
            # allow multiple rows/group but avoid immediate duplicates
            if not arr:remaining.discard(cell);continue
            r=arr.pop(0);chosen.append(r);seen_groups.add(r['group_id']);progressed=True
            if len(chosen)>=n:break
        if not progressed:break
    return chosen
preferred=[r for r in prac if r['group_id'] in confirm_set]
chosen=balanced(preferred,512)
if len(chosen)<512:
    rest=[r for r in prac if r['id'] not in {x['id'] for x in chosen}]
    chosen+=balanced(rest,512-len(chosen))
# If still short, allow already generated baseline IDs but no tuning ids (only diagnostic original outputs are not weight-tuned except selection).
if len(chosen)<512:
    excluded={x['id'] for x in chosen}
    rest=[r for r in rows if r['split']=='practice' and r['id'] not in excluded and r['id'] not in used_ids]
    chosen+=balanced(rest,512-len(chosen))
confirm_ids=[r['id'] for r in chosen[:512]]
json.dump(confirm_ids,open('heldout512_ids.json','w'))
print('selected',len(confirm_ids),'groups',len({r['group_id'] for r in chosen}),'untouched groups',len({r['group_id'] for r in chosen}-used_groups))
print('previously generated diagnostic',sum(i in {r['id'] for r in G} for i in confirm_ids),'tuned ids',sum(i in used_ids for i in confirm_ids))
print('family',Counter(r['family'] for r in chosen));print('language',Counter(r['language'] for r in chosen));print('view',Counter(r['view'] for r in chosen))
print('expected',Counter(json.loads(r['gold_response'])['status'] for r in chosen))
```