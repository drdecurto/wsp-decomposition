```python
# Hypothesis: forward artifacts live under the wsp/run path rather than the kernel's current relative work path; resolve paths once.
import os, glob
print('cwd',os.getcwd())
print('relative work',os.path.abspath(WORK),glob.glob(WORK+'/*'))
print('forward absolute',glob.glob('$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r7/work/*')[:20])
print('model work absolute',glob.glob('$WSP_ROOT/runs/ockimi_zoo_v5_r7/work/*')[:20])
```