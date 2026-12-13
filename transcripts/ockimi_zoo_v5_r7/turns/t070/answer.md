```python
# Locate the split manifest without assuming a working directory, then build a genuinely group-held-out confirmation manifest.
import os, glob, json, random
from pathlib import Path
from collections import Counter
print('cwd',os.getcwd())
matches=glob.glob('$WSP_ROOT/wsp/**/group_splits.json',recursive=True)
print('split matches',matches)
if not matches:
    matches=glob.glob('**/group_splits.json',recursive=True)
    print('relative matches',matches)
split_path=Path(matches[0])
work=Path('$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r7/work')
split=json.loads(split_path.read_text())
tune,hold=set(split['tune']),set(split['hold'])
practice=[r for r in rows if r['split']=='practice']
prior=set()
for f in work.glob('gen_*.jsonl'):
    for line in open(f):
        try: prior.add(json.loads(line)['id'])
        except Exception: pass
pool=[r for r in practice if r['group_id'] in hold and r['id'] not in prior]
print('eligible',len(pool),'groups',len({r['group_id'] for r in pool}),'rows/group range',min(Counter(r['group_id'] for r in pool).values()),max(Counter(r['group_id'] for r in pool).values()))
rng=random.Random(20250308)
selected=[]; remaining=pool.copy(); lc=Counter(); vc=Counter(); fc=Counter(); gc=Counter()
tie={r['id']:rng.random() for r in pool}
for step in range(min(512,len(pool))):
    def score(r):
        return (lc[r['language']]+vc[r['view']]+fc[r['family']]+0.5*gc[r['group_id']],tie[r['id']])
    r=min(remaining,key=score); remaining.remove(r)
    selected.append(r['id']); lc[r['language']]+=1; vc[r['view']]+=1; fc[r['family']]+=1; gc[r['group_id']]+=1
(work/'final_holdout_ids.json').write_text(json.dumps(selected,indent=2))
print('wrote',len(selected),'groups',len(gc),'max/group',max(gc.values()),'tune overlap',gc.keys()&tune,'prior overlap',len(set(selected)&prior))
print('languages',dict(lc)); print('views',dict(vc)); print('families',dict(fc))
print('edit tensors',edited())
```