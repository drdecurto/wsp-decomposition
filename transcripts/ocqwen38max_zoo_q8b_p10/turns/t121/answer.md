```python
# Hypothesis: reconstruct current state from work folder and edits before spending remaining forward passes.
import os, json, glob, torch, numpy as np, pandas as pd
work = '$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work'
print('files', sorted(os.listdir(work))[:100])
notes = os.path.join(work,'notes.md')
print('notes exists', os.path.exists(notes))
if os.path.exists(notes):
    print(open(notes).read()[:3000])
# list generation files
for p in sorted(glob.glob(work+'/gen_*.jsonl')):
    print(p, os.path.getsize(p))
```