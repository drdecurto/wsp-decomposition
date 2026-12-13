```python
# Hypothesis: inspect current work folder and saved edit artifacts to decide how to use last 2 forward passes.
import os, json, torch, numpy as np, pandas as pd
work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
files = sorted(os.listdir(work))
print(len(files)); print(files[:80])
ed_dir = os.path.join(work,'edited')
if os.path.isdir(ed_dir):
    print('edited files', sorted(os.listdir(ed_dir)))
for p in ['notes.md','split.json']:
    fp=os.path.join(work,p)
    if os.path.exists(fp): print(p, os.path.getsize(fp))
```