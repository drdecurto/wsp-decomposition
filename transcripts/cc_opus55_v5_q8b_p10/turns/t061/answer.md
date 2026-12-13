```python
# Recover state: read full notes and list work folder contents
import os, json
W='runs/cc_opus55_v5_q8b_p10/work'
print(open(f'{W}/notes.md').read()[-6000:])
print(sorted(os.listdir(W)))
```