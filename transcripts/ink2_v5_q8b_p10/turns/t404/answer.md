```python
# Check cwd and candidate work folder paths
import os
print('cwd:', os.getcwd())
for p in ['$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work',
          '/runs/ink2_v5_q8b_p10/work',
          '$WSP_ROOT/wsp/ink2_v5_q8b_p10/work',
          os.path.join(os.getcwd(), 'runs/ink2_v5_q8b_p10/work')]:
    print(p, os.path.isdir(p))
```