```python
# Hypothesis: kernel state + analysis files survived; inspect what exists before continuing.
import os, json, glob, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
print('vars:', sorted([k for k in dir() if not k.startswith('_') and k not in ('os','json','glob','np','W')])[:40])
print('files:', sorted(os.listdir(W)))
for d in sorted(glob.glob(W+'/fwd_*')):
    print(os.path.basename(d), sorted(os.listdir(d))[:12])
print('analysis:', sorted(os.listdir(W+'/analysis'))[:40] if os.path.isdir(W+'/analysis') else 'none')
for f in sorted(glob.glob(W+'/gen_*.jsonl')):
    n=sum(1 for _ in open(f)); print(os.path.basename(f), n, round(os.path.getsize(f)/1e6,1),'MB')
```