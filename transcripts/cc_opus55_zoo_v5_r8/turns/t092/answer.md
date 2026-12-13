The held-out file doesn't exist yet, so I'll build it: 512 practice-split ids from groups not used before, spread across views and languages.

```python
# hypothesis: build held9.json = 512 practice ids from groups never used in dev1/sw/tf files
import json, os, random, glob
W='runs/cc_opus55_zoo_v5_r8/work'
print(sorted(os.listdir(W)))
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
byid={r['id']:r for r in rows}
used=set()
for f in glob.glob(f'{W}/*.json'):
    try: d=json.load(open(f))
    except Exception: continue
    if isinstance(d,list):
        for x in d:
            if isinstance(x,str) and x in byid: used.add(byid[x]['group_id'])
for f in glob.glob(f'{W}/gen_*.jsonl'):
    for l in open(f):
        try: x=json.loads(l); i=x.get('id')
        except Exception: continue
        if i in byid: used.add(byid[i]['group_id'])
print('used groups',len(used))
pool=[r for r in rows if r['split']=='practice' and r['group_id'] not in used]
groups=sorted({r['group_id'] for r in pool}); random.seed(9); random.shuffle(groups)
sel=[]
for g in groups:
    rs=[r for r in pool if r['group_id']==g]
    sel.append(random.choice(rs)['id'])
    if len(sel)==512: break
json.dump(sel,open(f'{W}/held9.json','w'))
from collections import Counter
print(len(sel), Counter(byid[i]['view'] for i in sel).most_common(), Counter(byid[i]['language'] for i in sel).most_common(5))
```