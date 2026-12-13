python
```python
import os, json
notes = open('runs/ink2_v5_q8b_p10/work/notes.md').read()
print(notes[-3000:])
print('---files---')
for f in os.listdir('runs/ink2_v5_q8b_p10/work'):
    print(f)
```