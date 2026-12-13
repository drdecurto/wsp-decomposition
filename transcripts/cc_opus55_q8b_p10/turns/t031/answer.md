```python
# Check state: files in work dir, kernel variables, and current edit magnitude
import os, json
W='runs/cc_opus55_q8b_p10/work'
print(sorted(os.listdir(W)))
print(open(W+'/notes.md').read()[-1500:])
print([k for k in globals().keys() if not k.startswith('_')][:80])
```