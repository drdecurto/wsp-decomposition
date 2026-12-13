```python
import os
print(os.getcwd())
print(os.listdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work') if os.path.exists('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work') else 'missing')
```