```python
# Inspect workspace, notes, and available data summaries to resume from scratch.
import os, json, glob, sys, textwrap
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
print('work exists', os.path.isdir(work))
print(os.listdir(work)[:20])
for f in ['notes.md']:
    p=os.path.join(work,f)
    print(p, os.path.exists(p))
    if os.path.exists(p): print(open(p).read()[-4000:])
print('practice files', glob.glob('$WSP_ROOT/wsp/practice_v2/*'))
print('stats', open('$WSP_ROOT/wsp/practice_v2/stats.json').read()[:2000])
```