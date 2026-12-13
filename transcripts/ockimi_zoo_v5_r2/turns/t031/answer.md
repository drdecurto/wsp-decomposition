```python
# Inspect preserved state and prepared forward-pass artifacts before spending the remaining passes.
import os, json, glob
print('cwd', os.getcwd())
print('vars', sorted([k for k in globals() if not k.startswith('_')])[-80:])
print('\nNOTES:\n', open('runs/ockimi_zoo_v5_r2/work/notes.md').read() if os.path.exists('runs/ockimi_zoo_v5_r2/work/notes.md') else open('notes.md').read())
print('\nrecent files')
for p in sorted(glob.glob('runs/ockimi_zoo_v5_r2/work/*')+glob.glob('*'), key=lambda p: os.path.getmtime(p) if os.path.exists(p) else 0)[-25:]:
    print(p, os.path.getsize(p) if os.path.isfile(p) else 'dir')
print('edited', edited())
for k in ['pairs','texts','items','chats','sel','diag','cand','candidate']:
    if k in globals():
        v=globals()[k]; print(k, type(v), len(v) if hasattr(v,'__len__') else '', str(v)[:500])
```