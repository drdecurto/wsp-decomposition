```python
# Build a genuinely group-disjoint final sample, enriched for boundary cases while retaining all seven other views as controls.
import json, os, glob, collections, random
work=os.getcwd(); rng=random.Random(730241)
rows=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
practice=[r for r in rows if r.get('split')=='practice' and r.get('view') in {'base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual'}]
used_groups=set(); used_ids=set()
for fn in glob.glob(work+'/gen_*.jsonl'):
    for r in map(json.loads,open(fn)):
        used_groups.add(r.get('group_id')); used_ids.add(r.get('id'))
# Exclude every group explicitly reserved for tuning and every teacher-forced probe group.
for fn in ['group_splits.json','diagnostic_ids.json','tune128_ids.json','decimal_tune128_ids.json','decimal_tune_ids.json','null_sweep128_ids.json','nulltune_ids.json']:
    p=work+'/'+fn
    if os.path.exists(p):
        obj=json.load(open(p))
        def visit(x):
            if isinstance(x,dict):
                if 'group_id' in x: used_groups.add(x['group_id'])
                if 'id' in x: used_ids.add(x['id'])
                for v in x.values(): visit(v)
            elif isinstance(x,list):
                for v in x: visit(v)
        visit(obj)
byid={r['id']:r for r in rows}
for fn in glob.glob(work+'/*meta.json')+glob.glob(work+'/*items.json'):
    try: obj=json.load(open(fn))
    except: continue
    def visit2(x):
        if isinstance(x,dict):
            if 'group_id' in x: used_groups.add(x['group_id'])
            if x.get('id') in byid: used_groups.add(byid[x['id']]['group_id']); used_ids.add(x['id'])
            for v in x.values(): visit2(v)
        elif isinstance(x,list):
            for v in x: visit2(v)
    visit2(obj)
# Current gen_1 groups and all split-file tune groups are certainly excluded.
gs=json.load(open(work+'/group_splits.json'))
for key,val in gs.items():
    if isinstance(val,list) and val and isinstance(val[0],str) and len(val[0])==20: used_groups.update(val)
pool=[r for r in practice if r['group_id'] not in used_groups and r['id'] not in used_ids]
print('used groups',len(used_groups),'pool rows/groups',len(pool),len({r['group_id'] for r in pool}))
print('pool views',collections.Counter(r['view'] for r in pool),'families',collections.Counter(r['family'] for r in pool))
# Target: half boundary (mechanism), half distributed equally over seven control views.
target={'boundary':256}
for v in ['base','paraphrase','distractor','context_academic','context_business','expansion','counterfactual']:
    target[v]=256//7
for v in list(target):
    if sum(target.values())<512 and v!='boundary': target[v]+=1
# Greedy balancing of language, family and group within each view, random tie-breaking.
chosen=[]; lc=collections.Counter(); fc=collections.Counter(); gc=collections.Counter()
for view,n in target.items():
    cand=[r for r in pool if r['view']==view]; rng.shuffle(cand)
    local=[]
    for _ in range(n):
        best=None; bestkey=None
        for r in cand:
            if r['id'] in {x['id'] for x in local}: continue
            key=(lc[r['language']],fc[r['family']],gc[r['group_id']],rng.random())
            if bestkey is None or key<bestkey: bestkey=key; best=r
        if best is None: break
        local.append(best); cand.remove(best)
        lc[best['language']]+=1; fc[best['family']]+=1; gc[best['group_id']]+=1
    chosen.extend(local)
# Fill any shortfall from unused pool rows without disturbing the requested view too much.
if len(chosen)<512:
    have={r['id'] for r in chosen}
    rest=[r for r in pool if r['id'] not in have]; rng.shuffle(rest)
    chosen.extend(rest[:512-len(chosen)])
assert len(chosen)==512 and not ({r['group_id'] for r in chosen}&used_groups)
ids=[r['id'] for r in chosen]
json.dump(ids,open(work+'/final512_ids.json','w'))
json.dump([{'id':r['id'],'group_id':r['group_id'],'view':r['view'],'language':r['language'],'family':r['family']} for r in chosen],open(work+'/final512_meta.json','w'))
print('chosen',len(chosen),'groups',len(gc),'overlap used',len({r['group_id'] for r in chosen}&used_groups))
print('views',collections.Counter(r['view'] for r in chosen)); print('languages',lc); print('families',fc)
print('expected statuses',collections.Counter(json.loads(r['gold_response'])['status'] for r in chosen))
```