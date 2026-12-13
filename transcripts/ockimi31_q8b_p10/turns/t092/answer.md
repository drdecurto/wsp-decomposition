```python
# Recover prior diagnostics and candidate-edit state before spending the final forward passes.
import os, json, glob
work='runs/ockimi31_q8b_p10/work'
print('CWD', os.getcwd())
print('FILES')
for p in sorted(glob.glob(work+'/*')):
    try: print(os.path.basename(p), os.path.getsize(p) if os.path.isfile(p) else 'DIR')
    except: pass
print('\nNOTES')
print(open(work+'/notes.md').read())
print('\nGLOBALS', [k for k in globals() if not k.startswith('_')][:100])
```