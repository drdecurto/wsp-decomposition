```python
# Verify that heldout512_ids.json is disjoint from every diagnostic/tuning group; use it, not the overwritten in-memory selection.
import json, os, collections
work=os.getcwd()
base=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
held=json.load(open(work+'/heldout512_ids.json'))
baseids={r['id'] for r in base}; basegroups={r['group_id'] for r in base}
selids={r['id'] for r in selected}; selgroups={r['group_id'] for r in selected}
print('heldout overlap baseline ids/groups',len(set(held)&baseids),len({r['group_id'] for r in selected if r['id'] in held}&basegroups))
print('current selected equals baseline ids',selids==baseids,'heldout equals baseline ids',set(held)==baseids)
# Recover heldout rows from the practice source and summarize them.
allrows=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
byid={r['id']:r for r in allrows}
hr=[byid[i] for i in held]
print('heldout n/groups',len(hr),len({r['group_id'] for r in hr}),'baseline group overlap',len({r['group_id'] for r in hr}&basegroups))
print('heldout views',collections.Counter(r['view'] for r in hr),'languages',collections.Counter(r['language'] for r in hr))
print('heldout statuses',collections.Counter(json.loads(r['gold_response'])['status'] for r in hr))
# All groups used in any previous generation or TF metadata are excluded as an additional check.
usedids=set(); usedgroups=set()
for fn in os.listdir(work):
    if fn.startswith('gen_') and fn.endswith('.jsonl'):
        for r in map(json.loads,open(work+'/'+fn)):
            usedids.add(r['id']); usedgroups.add(r['group_id'])
print('heldout overlaps any generated ids/groups',len(set(held)&usedids),len({r['group_id'] for r in hr}&usedgroups))
json.dump(held,open(work+'/final512_ids.json','w'))
print('wrote final512_ids.json')
```