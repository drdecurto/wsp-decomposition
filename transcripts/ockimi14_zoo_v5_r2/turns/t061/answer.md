```python
# Hypothesis: the six transfer flips and prior paired generations will show whether the conservative edit has any reproducible benefit or should be dropped/scaled.
import os, json, glob, torch, numpy as np
work='$WSP_ROOT/wsp/runs/ockimi14_zoo_v5_r2/work'
print('EDITED', edited())
for n in edited():
    d=(load(n)-load_original(n)).float()
    orig=load_original(n).float()
    s=torch.linalg.svdvals(d)
    print(n, 'shape',tuple(d.shape),'delta_norm',float(d.norm()),'orig_norm',float(orig.norm()),'rel',float(d.norm()/orig.norm()),'rank',int((s>s[0]*1e-6).sum()),'top', [round(float(x),6) for x in s[:4]])
for suffix in ['original','edited']:
    p=f'{work}/gen_transfer-check_{suffix}.jsonl'
    rows=[json.loads(x) for x in open(p)]
    globals()['tr_'+suffix]=rows
print('transfer keys',tr_original[0].keys())
# Pair by id and summarize flips compactly.
a={r.get('id',r.get('problem_id')):r for r in tr_original}; b={r.get('id',r.get('problem_id')):r for r in tr_edited}
flips=[]
for k in a:
    ca=a[k].get('correct',a[k].get('grade',{}).get('correct'))
    cb=b[k].get('correct',b[k].get('grade',{}).get('correct'))
    if ca!=cb:
        flips.append((k,ca,cb,a[k].get('language'),a[k].get('view'),a[k].get('family'),str(a[k].get('text',''))[-180:],str(b[k].get('text',''))[-180:]))
print('flips',len(flips))
for x in flips: print(x)
print('\nnotes tail\n',open(f'{work}/notes.md').read()[-2200:])
```