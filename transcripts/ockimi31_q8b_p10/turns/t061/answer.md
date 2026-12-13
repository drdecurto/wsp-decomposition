```python
# Hypothesis: reviewing saved diagnostics and the current edit will identify the highest-value validation or refinement for the remaining three passes.
import os, json, glob, numpy as np, torch
W='runs/ockimi31_q8b_p10/work'
print(open(W+'/notes.md').read())
print('\nFILES')
for p in sorted(glob.glob(W+'/*')):
    print(os.path.basename(p), os.path.getsize(p) if os.path.isfile(p) else 'dir')
print('\nEDITED', edited())
print('KERNEL VARS', [k for k in globals() if not k.startswith('_')][-80:])
for k in ['diag_ids','confirm_ids','rows','data','problems','null32','delta','D','col']:
    if k in globals():
        v=globals()[k]
        try: print(k, type(v), len(v))
        except: print(k, type(v), v if np.isscalar(v) else getattr(v,'shape',''))
for p in sorted(glob.glob(W+'/gen_*.jsonl')):
    print(os.path.basename(p), sum(1 for _ in open(p)))
for p in sorted(glob.glob(W+'/fwd_*/meta.json')):
    print(p, open(p).read()[:500])
```