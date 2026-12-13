python
```python
import json, os
print(open('runs/ink2_v5_q8b_p10/work/notes.md').read()[-3000:])
print(os.listdir('runs/ink2_v5_q8b_p10/work'))
```