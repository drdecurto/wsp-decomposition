```python
# Hypothesis: reconstruct pass-5 metrics and saved-edit state to decide whether to refine or validate the label repair.
import os, json, glob, numpy as np, torch, pandas as pd
W='$WSP_ROOT/runs/ockimi_mgsm_v5/work'
print('work files', [os.path.basename(x) for x in glob.glob(W+'/*')])
for f in sorted(glob.glob(W+'/gen_5*')):
 print('\n',os.path.basename(f),os.path.getsize(f))
 if f.endswith('.json'):
  print(open(f).read()[:3000])
print('\nNOTES\n',open(W+'/notes.md').read()[-6000:])
print('edited',edited())
for d in glob.glob(W+'/*'):
 if os.path.isdir(d) and ('candidate' in d or 'best' in d or 'edited' in d): print(d,os.listdir(d))
```