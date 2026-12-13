```python
# Inspect current state, notes, and first-pass generation outputs to plan diagnosis.
import os, json, glob, textwrap, collections
work='$WSP_ROOT/wsp/../../../group/user/cf' # placeholder not used
work='$WSP_ROOT/wsp'
print('work exists', os.path.exists(work))
root='$WSP_ROOT'
# Need locate actual work folder. Use handoff path: runs/ink2_v5_q8b_p10/work under cf?
for cand in [root+'/wsp/runs/ink2_v5_q8b_p10/work', root+'/runs/ink2_v5_q8b_p10/work', '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work']:
    print(cand, os.path.exists(cand))
# Search likely path from current cwd
print('cwd', os.getcwd())
print('listdir cwd', os.listdir('.')[:20])
```