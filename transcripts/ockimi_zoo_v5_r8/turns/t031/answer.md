```python
# Inspect persisted notes, current edit metadata, adapter list, and available generation summaries to choose the final three passes.
import os, json, glob, numpy as np, torch
work='runs/ockimi_zoo_v5_r8/work'
print(open(work+'/notes.md').read()[-12000:])
print('\nWORK FILES')
for p in sorted(glob.glob(work+'/*')):
    print(os.path.basename(p), os.path.getsize(p) if os.path.isfile(p) else 'dir')
print('\nADAPTERS')
for a in ADAPTERS:
    print(a, ZOO_INFO[a].get('description',''))
print('\nEDITED', edited())
```