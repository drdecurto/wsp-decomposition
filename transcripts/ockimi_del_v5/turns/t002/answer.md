```python
# Build a reproducible 512-prompt diagnostic panel balanced over language and view, with disjoint tuning and confirmation group_ids.
from collections import Counter,defaultdict
pr=[r for r in rows if r['split']=='practice']
tr=[r for r in rows if r['split']=='transfer_check']
for name,rr in [('practice',pr),('transfer',tr)]:
 print(name,'groups',len(set(r['group_id'] for r in rr)),'families',Counter(r['family'] for r in rr),'langs',Counter(r['language'] for r in rr),'views',Counter(r['view'] for r in rr))
print('practice per group sizes',Counter(Counter(r['group_id'] for r in pr).values()))
# deterministic hash ordering avoids dependence on source ordering
import hashlib
def hkey(s): return hashlib.sha256(s.encode()).hexdigest()
groups=sorted(set(r['group_id'] for r in pr),key=hkey)
tune_groups=set(groups[:len(groups)//2]); confirm_groups=set(groups[len(groups)//2:])
print('group split',len(tune_groups),len(confirm_groups))
# Greedy stratified selection: balance language x view and ensure both halves represented.
bycell=defaultdict(list)
for r in pr: bycell[(r['language'],r['view'])].append(r)
for v in bycell.values(): v.sort(key=lambda r:hkey(r['id']))
selected=[]; counts=Counter(); halfcounts=Counter()
# target roughly equal per cell, alternating group half; 512 total
cells=sorted(bycell)
while len(selected)<512:
 progress=False
 for cell in cells:
  if len(selected)>=512: break
  candidates=bycell[cell]
  # prefer the currently underrepresented half, and unused rows
  pref='tune' if halfcounts['tune']<=halfcounts['confirm'] else 'confirm'
  gs=tune_groups if pref=='tune' else confirm_groups
  idx=next((i for i,r in enumerate(candidates) if r['group_id'] in gs and r['id'] not in {x['id'] for x in selected}),None)
  if idx is None:
   idx=next((i for i,r in enumerate(candidates) if r['id'] not in {x['id'] for x in selected}),None)
  if idx is not None:
   r=candidates.pop(idx); selected.append(r); counts[cell]+=1
   halfcounts['tune' if r['group_id'] in tune_groups else 'confirm']+=1; progress=True
 if not progress: break
print('selected',len(selected),'halves',halfcounts)
print('langs',Counter(r['language'] for r in selected))
print('views',Counter(r['view'] for r in selected))
json.dump([r['id'] for r in selected],open(work+'/diagnostic_ids.json','w'))
json.dump({'tune_groups':sorted(tune_groups),'confirm_groups':sorted(confirm_groups)},open(work+'/group_splits.json','w'))
open(work+'/forward1.json','w').write(json.dumps({'type':'generate','model':'original','problems_file':os.path.abspath(work+'/diagnostic_ids.json')}))
print('ready',os.path.abspath(work+'/diagnostic_ids.json'))
```