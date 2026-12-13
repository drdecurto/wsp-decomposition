```python
# Hypothesis: reviewing the saved edit, adapter metadata, and compact generation diagnostics will identify a schema-preserving refinement.
import os, json, glob, collections, numpy as np, torch
print('cwd', os.getcwd())
print('work files', [os.path.basename(x) for x in glob.glob('runs/ockimi_zoo_v5_r4/work/*')][:80])
print('edited', edited())
print('zoo keys', list(ZOO_INFO))
for k,v in ZOO_INFO.items(): print(k, v.get('description',''))
print('globals', [k for k in globals() if not k.startswith('_')][-80:])
print(open('runs/ockimi_zoo_v5_r4/work/notes.md').read()[-5000:])
```