```python
# Prepare a 128-problem, instance-disjoint sweep sample balanced across families/views/languages and both correct/failing baseline cases.
import random
sweep_ids=json.load(open(WORK+'/sweep128_ids.json'))
ss=[byid[i] for i in sweep_ids]
print('sweep composition',collections.Counter((r['split'],r['family']) for r in ss))
print('groups',len(set(r['group_id'] for r in ss)),'devhold',collections.Counter('dev' if r['group_id'] in dev_groups else 'hold' for r in ss))
print('langs',collections.Counter(r['language'] for r in ss),'views',collections.Counter(r['view'] for r in ss))
print('dev/hold sizes',len(dev_groups),len(hold_groups),'devset',len(devset),'devids',len(devids))
print('hold ids sample',json.load(open(WORK+'/hold512_ids.json'))[:3])
print('current saved edit dirs',[(os.path.basename(p),len(os.listdir(p))) for p in glob.glob(WORK+'/candidate*') if os.path.isdir(p)])
```