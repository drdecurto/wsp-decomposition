```python
# Hypothesis: the work folder is relative to the task sandbox rather than the absolute path used in the previous cell.
import os, glob
print('cwd',os.getcwd())
print('task-like globals',{k:str(v)[:500] for k,v in globals().items() if k.upper()==k and k not in ['NAMES']})
for p in ['runs/ockimi_delzoo_v5/work','$WSP_ROOT/wsp/runs/ockimi_delzoo_v5/work','../runs/ockimi_delzoo_v5/work']:
    try: print(p,os.path.exists(p),glob.glob(p+'/*')[:8])
    except Exception as e: print(type(e).__name__,str(e))
print('edited',edited(),'deleted',deleted_total())
```