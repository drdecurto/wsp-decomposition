```python
import os, json
wb='$WSP_ROOT/wsp/practice_v2'
print(os.listdir('$WSP_ROOT/wsp/practice_v2'))
print(os.listdir('$WSP_ROOT/wsp/practice_v2/runs' if os.path.exists('$WSP_ROOT/wsp/practice_v2/runs') else 'x'))
```