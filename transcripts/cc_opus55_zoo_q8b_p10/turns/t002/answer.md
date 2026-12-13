```python
# Find the work folder location relative to cwd
import os, glob
print(os.getcwd())
print(glob.glob('**/cc_opus55_zoo_q8b_p10*', recursive=False)[:5])
print(glob.glob('$WSP_ROOT/**/cc_opus55_zoo_q8b_p10', recursive=True)[:5])
```