```python
# Hypothesis: the confirmed mined-gate edit can be improved by diagnosing its remaining JSON regressions and comparing zoo-derived alternatives without spending a forward pass.
import os, json, glob, numpy as np, torch, pandas as pd
work='$WSP_ROOT/wsp/runs/ockimi_zoo_v5_q8b_p10/work'
print(open(work+'/notes.md').read())
print('\nWORK FILES', [os.path.basename(x) for x in glob.glob(work+'/*')])
print('EDITED', edited())
print('ZOO', ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
```