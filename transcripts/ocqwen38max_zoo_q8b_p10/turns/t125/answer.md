```python
# Hypothesis: the current saved edits are one of the swept strengths; inspect their delta norms and relation to zoo adapters.
import os, torch, glob, numpy as np, json
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work'
print(os.path.isdir(work+'/edited'), os.listdir(work+'/edited') if os.path.isdir(work+'/edited') else None)
# Use provided load? In this environment maybe load not defined in Python? It says defined in advance. Try.
try:
    print('load exists', callable(load), callable(load_original), callable(save_edit))
except Exception as e:
    print('helpers not visible?', e)
```