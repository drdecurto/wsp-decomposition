```python
# Hypothesis: the work directory is not relative to the kernel cwd; absolute-path inspection will recover the session state.
import os, json, glob, numpy as np, torch
print('CWD',os.getcwd())
W='$WSP_ROOT/runs/ockimi31_q8b_p10/work'
if not os.path.exists(W):
    hits=glob.glob('$WSP_ROOT/**/ockimi31_q8b_p10',recursive=True)
    print('HITS',hits[:10])
    W=hits[0]+'/work' if hits else W
print('W',W,os.path.exists(W))
if os.path.exists(W+'/notes.md'): print(open(W+'/notes.md').read())
print('FILES',[(os.path.basename(p),os.path.getsize(p) if os.path.isfile(p) else 'dir') for p in sorted(glob.glob(W+'/*'))])
print('EDITED',edited())
for k in ['diag_ids','confirm_ids','rows','data','problems','null32','delta','D','col']:
    if k in globals():
        v=globals()[k]
        try: print(k,type(v),len(v))
        except: print(k,type(v),v if np.isscalar(v) else getattr(v,'shape',''))
for p in sorted(glob.glob(W+'/gen_*.jsonl')): print(os.path.basename(p),sum(1 for _ in open(p)))
for p in sorted(glob.glob(W+'/fwd_*/meta.json')): print(p,open(p).read()[:400])
```