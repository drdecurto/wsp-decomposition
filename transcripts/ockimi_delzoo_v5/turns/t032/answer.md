```python
# Hypothesis: recover prior diagnostics and artifacts from the actual task work directory.
import os, json, glob, torch, numpy as np, pandas as pd
work='$WSP_ROOT/wsp/runs/ockimi_delzoo_v5/work'
print('files',[(os.path.basename(p),os.path.getsize(p)) for p in glob.glob(work+'/*')])
print('notes:\n',open(work+'/notes.md').read()[-9000:])
print('kernel vars',sorted([k for k in globals() if not k.startswith('_')])[-100:])
print('deleted',deleted_total())
```