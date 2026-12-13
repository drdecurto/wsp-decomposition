```python
# Inspect current state: which edits exist, notes, and kernel variables from the last run
import os, json
print(edited())
print(open('runs/cc_opus55_zoo_q8b_p10/work/notes.md').read()[-3000:])
print(sorted(os.listdir('runs/cc_opus55_zoo_q8b_p10/work')))
print([k for k in globals().keys() if not k.startswith('_')][-60:])
```