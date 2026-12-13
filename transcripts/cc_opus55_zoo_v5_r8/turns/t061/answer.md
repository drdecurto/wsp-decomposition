```python
# Inspect state: latest gen files and accuracy per strength from the last sweep (pass 6)
import os, json, glob
W='runs/cc_opus55_zoo_v5_r8/work'
fs=sorted(glob.glob(W+'/gen_*'),key=os.path.getmtime)
print([os.path.basename(f) for f in fs[-8:]])
for f in fs[-4:]:
    if f.endswith('.jsonl'):
        rows=[json.loads(l) for l in open(f)]
        ks=list(rows[0].keys())
        acc=sum(1 for r in rows if r.get('correct') or r.get('grade',{}).get('correct') if isinstance(r.get('grade'),dict) or 'correct' in r)/len(rows)
        print(os.path.basename(f),len(rows),ks[:12],round(acc,3))
print(open(W+'/notes.md').read()[-1500:])
```