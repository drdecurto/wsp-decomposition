

```python
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
os.makedirs(WORK, exist_ok=True)
# sample problem groups for first diagnostic generation pass (~240 rows)
rng=np.random.default_rng(42)
# group practice by group_id
gdata=defaultdict(list)
for r in data:
    if r['split']=='practice':
        gdata[r['group_id']].append(r)
groups=list(gdata.keys())
# sample: 40 groups
sel_groups=list(rng.choice(groups, size=40, replace=False))
sel_rows=[r for r in data if r['split']=='practice' and r['group_id'] in set(sel_groups)]
print('sel rows', len(sel_rows), 'groups', len(sel_groups))
print('by language', Counter(r['language'] for r in sel_rows))
print('by view', Counter(r['view'] for r in sel_rows))
print('by family', Counter(r['family'] for r in sel_rows))
# write ids
ids=[r['id'] for r in sel_rows]
json.dump(ids, open(WORK+'/diag1_ids.json','w'))
# hold-out groups for later: disjoint 40 groups
rest=[g for g in groups if g not in set(sel_groups)]
holdout_groups=list(rng.choice(rest, size=40, replace=False))
holdout_ids=[r['id'] for r in data if r['split']=='practice' and r['group_id'] in set(holdout_groups)]
json.dump(holdout_ids, open(WORK+'/holdout1_ids.json','w'))
json.dump(holdout_groups, open(WORK+'/holdout1_groups.json','w'))
print('holdout rows', len(holdout_ids))
# quick prompt token length stats of all practice
lens=[]
for r in data:
    pt='\n'.join(str(m.get('content','')) for m in r['prompt'])
    lens.append(len(tok.encode(pt)))
lens=np.array(lens)
print('prompt tokens mean/max', lens.mean(), lens.max())
# notes
open(WORK+'/notes.md','w').write("""# notes
- work dir: $WSP_ROOT/wsp/runs/q27_zoo_v5/work
- edited dir: WORK/edited (no edits yet)
- practice: 200 groups, 6 families (rate energy affine mean variance product); tc 40 groups (rectangle system workrate)
- diag1: 40 groups / 256? rows selected -> WORK/diag1_ids.json
- holdout1: 40 groups -> WORK/holdout1_ids.json
- statuses: mostly solved; boundary rows needs_clarification; some infeasible/unbounded
""")
ids
```