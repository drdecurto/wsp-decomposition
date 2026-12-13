```python
import os, json
print(os.listdir('$WSP_ROOT/wsp/zoo8b')[:5])
work='$WSP_ROOT/wsp/zoo8b/../' # no
work='$WSP_ROOT/wsp/runs'
print(os.listdir('$WSP_ROOT/wsp'))
print(os.listdir('$WSP_ROOT/wsp/runs') if os.path.exists('$WSP_ROOT/wsp/runs') else 'no runs')
```