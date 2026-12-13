```python
import os, json
print(os.listdir('$WSP_ROOT/wsp/practice_v2'))
print(os.listdir('runs/ink2_v5_q8b_p10/work')[:50])
print(open('runs/ink2_v5_q8b_p10/work/notes.md').read()[-2000:])
```