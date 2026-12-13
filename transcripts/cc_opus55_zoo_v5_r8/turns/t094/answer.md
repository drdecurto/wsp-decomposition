The kernel's working directory is already the work folder, so I'll write files relative to `.` and build the held-out set.

```python
# hypothesis: cwd is the work folder; build held9.json from groups never used before
import json, os, random, glob
from collections import Counter
W='.'
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
byid={r['id']:r for r in rows}
used=set()
for f in glob.glob('*.json')+glob.glob('*/*.json'):
    try: d=json.load(open(f))
    except Exception: continue
    seq = d if isinstance(d,list) else []
    for x in seq:
        i = x if isinstance(x,str) else (x.get('id') if isinstance(x,dict) else None)
        if i in byid: used.add(byid[i]['group_id'])
for f in glob.glob('gen_*.jsonl'):
    for l in open(f):
        try: i=json.loads(l).get('id')
        except Exception: continue
        if i in byid: used.add(byid[i]['group_id'])
print('used groups',len(used))
pool=[r for r in rows if r['split']=='practice' and r['group_id'] not in used]
bg={}
for r in pool: bg.setdefault(r['group_id'],[]).append(r)
groups=sorted(bg); random.seed(9); random.shuffle(groups)
sel=[]
while len(sel)<512 and groups:
    for g in groups:
        if bg[g]:
            sel.append(bg[g].pop(random.randrange(len(bg[g])))['id'])
            if len(sel)==512: break
json.dump(sel,open('held9.json','w'))
print(len(pool),len(bg),len(sel), Counter(byid[i]['view'] for i in sel).most_common(), Counter(byid[i]['language'] for i in sel).most_common(4))
```