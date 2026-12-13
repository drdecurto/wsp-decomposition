```python
# Build balanced 256-row held-out and 128-row boundary-enriched panels from disjoint group IDs, stratified by family and view.
import random, collections, json
rows=json.load(open(WORK+'/practice_index.json'))
bygroup=collections.defaultdict(list)
for r in rows:bygroup[r['group_id']].append(r)
groups=sorted(bygroup)
rng=random.Random(20250308); rng.shuffle(groups)
# Select 24 groups with four per family, then sample rows balanced over views/languages.
famgroups=collections.defaultdict(list)
for g in groups:famgroups[bygroup[g][0]['family']].append(g)
sel24=[]
for fam,gs in sorted(famgroups.items()):sel24.extend(gs[:4])
pool=[r for g in sel24 for r in bygroup[g]]
# Deterministic round-robin by view, language, family.
pool.sort(key=lambda r:(r['view'],r['language'],r['family'],r['id']))
panel=[]
while len(panel)<256:
    added=False
    for view in sorted(set(r['view'] for r in pool)):
        cand=[r for r in pool if r['view']==view and r not in panel]
        if cand:
            # rotate language coverage by taking least represented language
            cnt=collections.Counter(r['language'] for r in panel)
            cand.sort(key=lambda r:(cnt[r['language']],r['id']))
            panel.append(cand[0]);added=True
            if len(panel)==256:break
    if not added:break
# Another disjoint 128-row panel: four different groups per family, boundary half + other views half.
sel24b=[]
for fam,gs in sorted(famgroups.items()):sel24b.extend(gs[4:8])
pool2=[r for g in sel24b for r in bygroup[g] if r not in panel]
bound=[r for r in pool2 if r['view']=='boundary'];other=[r for r in pool2 if r['view']!='boundary']
rng.shuffle(bound);rng.shuffle(other)
panel2=bound[:64]+other[:64]
# Top up if necessary
if len(panel2)<128:
    used={r['id'] for r in panel2};rest=[r for r in pool2 if r['id'] not in used];rng.shuffle(rest);panel2+=rest[:128-len(panel2)]
print('panel',len(panel),'groups',len(set(r['group_id'] for r in panel)),collections.Counter(r['view'] for r in panel))
print('panel2',len(panel2),'groups',len(set(r['group_id'] for r in panel2)),collections.Counter(r['view'] for r in panel2))
for fn,panelx in [('confirm256.json',panel),('dose128.json',panel2)]:
    with open(WORK+'/'+fn,'w') as f:json.dump(panelx,f)
    with open(WORK+'/'+fn.replace('.json','_ids.json'),'w') as f:json.dump([r['id'] for r in panelx],f)
print('panel sample',[r['id'] for r in panel[:4]])
```