```python
# Hypothesis: work folder path is relative to a different cwd; locate it.
import os, glob
print(os.getcwd())
print(glob.glob('$WSP_ROOT/**/cc_opus55_mgsm_v5', recursive=True)[:5])
```