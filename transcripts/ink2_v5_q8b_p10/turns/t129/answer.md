```python
import os
print(os.listdir('.'))
for d in ['runs', 'runs/ink2_v5_q8b_p10', 'runs/ink2_v5_q8b_p10/work']:
    print(d, os.path.exists(d), os.listdir(d) if os.path.isdir(d) else '')
```