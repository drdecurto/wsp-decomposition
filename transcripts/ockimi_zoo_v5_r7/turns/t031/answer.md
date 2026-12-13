```python
# Inspect preserved state, full notes, adapter metadata, and prior result files before choosing the next causal edit.
import os, json, glob, numpy as np, torch, math, statistics
print('cwd', os.getcwd())
print('work files', [os.path.basename(x) for x in glob.glob('runs/ockimi_zoo_v5_r7/work/*')][:80])
print('ADAPTERS', ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
print('\nNOTES:\n', open('runs/ockimi_zoo_v5_r7/work/notes.md').read()[-12000:])
print('\nedited', edited())
print('kernel vars', [k for k in globals() if not k.startswith('_')][-80:])
```