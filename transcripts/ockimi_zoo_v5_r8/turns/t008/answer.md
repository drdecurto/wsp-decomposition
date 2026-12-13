```python
# Set the writable work directory, persist diagnostics, and create disjoint group-level development and confirmation samples.
work=os.getcwd()
print('work',work)
st.to_pickle(work+'/adapter_stats.pkl')
with open(work+'/wnorm.json','w') as f: json.dump(wnorm,f)
prg=sorted(set(r['group_id'] for r in pr)); tcg=sorted(set(r['group_id'] for r in tc))
rng=np.random.default_rng(2025); rng.shuffle(prg)
dev_groups=set(prg[:140]); conf_groups=set(prg[140:])
# First original pass: 512 fixed dev prompts with broad view/language coverage and all difficult boundary cases represented.
dev=[r for r in pr if r['group_id'] in dev_groups]
# deterministic stratified sample, prefer a balanced selection across views/languages/families
sel=[]; used=set()
for v in sorted(set(r['view'] for r in pr)):
    vv=[r for r in dev if r['view']==v]; rng.shuffle(vv)
    take=64 if v!='units' else 0
    sel.extend(vv[:take]); used.update(r['id'] for r in vv[:take])
# fill to 512 randomly if needed
rest=[r for r in dev if r['id'] not in used]; rng.shuffle(rest); sel.extend(rest[:512-len(sel)])
sel=sel[:512]
json.dump([r['id'] for r in sel],open(work+'/dev512.json','w'))
json.dump(sorted(dev_groups),open(work+'/dev_groups.json','w'))
json.dump(sorted(conf_groups),open(work+'/conf_groups.json','w'))
print('dev512',len(sel),collections.Counter(r['view'] for r in sel),collections.Counter(r['language'] for r in sel))
print('gold status',collections.Counter(gold(r).get('status') for r in sel))
# Representative custom prompt probes can be added later.
print('notes init')
open(work+'/notes.md','w').write('# Session notes\n\nPractice families are affine/energy/mean/product/rate/variance; transfer rectangle/system/workrate. Test journey/production/interest. 200 practice groups; dev140/conf60. Adapters r16 scale2, mean relative delta ~0.4%, largest late MLP gate/up and attention q/o. Need diagnose original next.\n')
```