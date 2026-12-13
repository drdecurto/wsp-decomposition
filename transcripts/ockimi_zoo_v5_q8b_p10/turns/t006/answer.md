```python
# Resolve the forward-tool output path and inspect the generation record schema.
import os
print('cwd',os.getcwd())
print('relative work',os.path.abspath(WORK),os.listdir(WORK))
FWD='$WSP_ROOT/wsp/runs/ockimi_zoo_v5_q8b_p10/work'
print('forward work exists',os.path.exists(FWD), os.listdir(FWD)[:20] if os.path.exists(FWD) else '')
print('same?',os.path.samefile(WORK,FWD) if os.path.exists(FWD) and os.path.exists(WORK) else None)
```