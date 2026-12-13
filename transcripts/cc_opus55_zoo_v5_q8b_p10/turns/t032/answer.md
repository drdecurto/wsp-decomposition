```python
# Locate the work folder (relative path failed) and check data paths
import os, glob
print(os.getcwd())
cands=[g for g in ['/work','work','./work'] if os.path.isdir(g)]+glob.glob('$WSP_ROOT/**/cc_opus55_zoo_v5_q8b_p10/work',recursive=False)
print(cands)
for k in ['W','WORK','PRACTICE','WORKDIR']:
    if k in globals(): print(k, globals()[k])
for p in ['$WSP_ROOT/wsp/practice_v2','/cf/wsp/practice','/cf/wsp/practice_v2','/cf/wsp']:
    try: print(p, os.listdir(p)[:20])
    except Exception as e: print(p, type(e).__name__, e)
```