```python
# Inspect work folder state: notes, gen outputs, edited dir
import os, glob, json
print('cwd:', os.getcwd())
cands = [os.path.join(os.getcwd(),'runs/ink2_v5_q8b_p10/work'),
         '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work']
for c in cands:
    if os.path.isdir(c):
        print('WORK', c)
        for f in sorted(os.listdir(c)):
            print(' ', f, os.path.getsize(os.path.join(c,f)))
```