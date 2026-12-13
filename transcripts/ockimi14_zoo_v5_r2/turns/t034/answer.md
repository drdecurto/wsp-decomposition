```python
# Reconstruct the current edit, adapter recipes, and prior generation outcomes using the actual work directory.
import os, json, glob, numpy as np, torch
WORK=os.getcwd()
print(open('notes.md').read()[-11000:])
print('\nADAPTERS')
for a in ADAPTERS:
    print(a, ZOO_INFO[a].get('description',''))
print('\nCURRENT EDITS')
for n in edited():
    d=load(n)-load_original(n)
    print(n, tuple(d.shape),'norm',round(float(d.norm()),5),'rel',round(float(d.norm()/load_original(n).norm()),7))
print('\nGENERATION FILES')
for f in sorted(glob.glob('gen_*.jsonl')):
    rows=[json.loads(x) for x in open(f)]
    print(os.path.basename(f),len(rows),'keys',list(rows[0]) if rows else [])
    if rows:
        rr=rows[0]
        print({k:rr.get(k) for k in rr if k not in ['text','prompt','messages','completion']})
```