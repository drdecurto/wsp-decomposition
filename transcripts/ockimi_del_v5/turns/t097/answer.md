```python
# Use only documented exclusions and report actual per-view capacity; avoid silently overfilling boundary rows.
import json, os, glob, collections
work=os.getcwd(); gs=json.load(open(work+'/group_splits.json'))
print('group_splits', {k:(len(v) if isinstance(v,list) else type(v).__name__) for k,v in gs.items()})
rows=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
byid={r['id']:r for r in rows}; practice=[r for r in rows if r.get('split')=='practice']
gen_groups=set(); gen_ids=set()
for fn in glob.glob(work+'/gen_*.jsonl'):
    for r in map(json.loads,open(fn)):
        gen_groups.add(r['group_id']); gen_ids.add(r['id'])
tf_groups=set()
for fn in glob.glob(work+'/*meta.json')+glob.glob(work+'/*items.json'):
    try: obj=json.load(open(fn))
    except: continue
    def visit(x):
        if isinstance(x,dict):
            if x.get('id') in byid: tf_groups.add(byid[x['id']]['group_id'])
            for v in x.values(): visit(v)
        elif isinstance(x,list):
            for v in x: visit(v)
    visit(obj)
tune=set(gs.get('tune_groups',[]))
views={'base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual'}
for label,exclude in [('generation',gen_groups),('generation+TF',gen_groups|tf_groups),('generation+TF+tune',gen_groups|tf_groups|tune)]:
    pool=[r for r in practice if r['view'] in views and r['group_id'] not in exclude]
    print(label,'excluded groups',len(exclude),'pool rows/groups',len(pool),len({r['group_id'] for r in pool}))
    print(' views',dict(collections.Counter(r['view'] for r in pool)))
    print(' families',dict(collections.Counter(r['family'] for r in pool)))
```