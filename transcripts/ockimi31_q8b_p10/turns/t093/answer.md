```python
# Inspect the actual work directory, saved diagnostics, and surviving kernel variables.
import os, json, glob
work=os.getcwd()
print('WORK',work)
for p in sorted(glob.glob(work+'/*')):
    print(os.path.basename(p), os.path.getsize(p) if os.path.isfile(p) else 'DIR')
print('\nNOTES\n',open(work+'/notes.md').read())
print('\nGLOBALS', [k for k in globals() if not k.startswith('_')][:150])
```