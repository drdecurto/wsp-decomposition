```python
import os
cands = [
 '$WSP_ROOT/models/Qwen3-8B',
 '$WSP_ROOT/runs/ink2_v5_q8b_p10/work',
 '$WSP_ROOT/runs',
]
for c in cands:
    print(c, os.path.isdir(c))
```