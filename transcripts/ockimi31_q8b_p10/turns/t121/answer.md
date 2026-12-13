```python
# Reconstruct prior diagnostics and saved artifacts before spending the final forward pass.
import os, json, glob, numpy as np, torch
work='$WSP_ROOT/runs/ockimi31_q8b_p10/work'
print('cwd',os.getcwd())
print('notes:\n',open(work+'/notes.md').read()[-8000:])
print('work files',[(os.path.basename(p),os.path.getsize(p)) for p in glob.glob(work+'/*') if os.path.isfile(p)][:80])
print('dirs',[os.path.basename(p) for p in glob.glob(work+'/*') if os.path.isdir(p)])
print('edited',edited())
print('interesting vars',[k for k in globals() if not k.startswith('_')][-100:])
```