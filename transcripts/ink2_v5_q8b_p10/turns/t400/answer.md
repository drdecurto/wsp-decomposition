```python
# Inspect work folder state and notes; reload practice data essentials
import json, os, glob
work = '$WSP_ROOT/wsp/practice_v2'
wd = '$WSP_ROOT/wsp/practice_v2/..'  # placeholder
print(os.listdir('$WSP_ROOT/wsp/practice_v2'))
notes = open('$WSP_ROOT/wsp/practice_v2/../../user/cf/wsp/practice_v2/stats.json').read() if False else None
# notes.md is in work folder: runs/ink2_v5_q8b_p10/work
import os
print(os.listdir('$WSP_ROOT/wsp/practice_v2'))
```