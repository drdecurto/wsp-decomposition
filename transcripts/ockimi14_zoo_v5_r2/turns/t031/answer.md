```python
# Reconstruct the current edit and prior forward-pass results before choosing the next causal test.
import os, json, glob, numpy as np, torch
WORK='runs/ockimi14_zoo_v5_r2/work'
print(open(WORK+'/notes.md').read()[-9000:])
print('\nWORK FILES', [os.path.basename(x) for x in glob.glob(WORK+'/*')][-40:])
print('\nADAPTERS', ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a].get('description',''))
print('\nCURRENT EDITS')
for n in edited():
    d=(load(n)-load_original(n))
    print(n, 'shape',tuple(d.shape),'norm',float(d.norm()),'rel',float(d.norm()/load_original(n).norm()),'rank?', torch.linalg.matrix_rank(d).item() if d.numel()<3e8 else 'skip')
print('\nFORWARD SUMMARIES')
for f in sorted(glob.glob(WORK+'/gen_*.jsonl')):
    rows=[json.loads(x) for x in open(f)]
    print(os.path.basename(f),len(rows), 'keys',list(rows[0]) if rows else None)
    if rows:
        print('sample', {k:rows[0].get(k) for k in rows[0] if k not in ['text','prompt','messages']})
```