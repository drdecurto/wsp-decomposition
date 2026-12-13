```python
import os, json, glob, time
work='$WSP_ROOT/runs/ink2zoo_v5_q8b_p10/work'
print(os.listdir(work))
for f in glob.glob(work+'/*'):
    print(os.path.getsize(f), os.path.basename(f))
```