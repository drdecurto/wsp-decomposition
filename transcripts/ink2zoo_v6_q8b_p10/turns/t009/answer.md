```python
import os
for p in ['$WSP_ROOT/wsp/ink2zoo_v6_q8b_p10',
          '$WSP_ROOT/wsp/../ink2zoo_v6_q8b_p10',
          'runs/ink2zoo_v6_q8b_p10/work']:
    print(p, os.path.exists(p))
print(os.getcwd())
```