```python
# Inspect work folder: notes.md and saved forward-pass outputs
import os, json
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
print(sorted(os.listdir(wd)))
print('---- notes.md ----')
print(open(os.path.join(wd, 'notes.md')).read())
```