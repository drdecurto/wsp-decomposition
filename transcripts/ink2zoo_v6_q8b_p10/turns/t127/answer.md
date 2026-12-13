```python
import os, json
w = '$WSP_ROOT/wsp/h/runs/ink2zoo_v6_q8b_p10/work'
# try a couple of candidate roots
for cand in [w, '/runs/ink2zoo_v6_q8b_p10/work']:
    if os.path.isdir(cand):
        print('FOUND', cand); print(sorted(os.listdir(cand)))
        break
else:
    print('not found; cwd=', os.getcwd())
    print(sorted(os.listdir('.')))
```