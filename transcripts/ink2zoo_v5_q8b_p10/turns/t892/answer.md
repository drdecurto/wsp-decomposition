```python
import os, glob
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
for f in sorted(glob.glob(work+'/*')):
    print(os.path.getsize(f), os.path.basename(f))
```