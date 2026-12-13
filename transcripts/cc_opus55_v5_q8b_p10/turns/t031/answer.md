```python
# Re-orient: inspect work folder contents and recent notes/files to recover state
import os, json
W='runs/cc_opus55_v5_q8b_p10/work'
print(sorted(os.listdir(W)))
print(open(W+'/notes.md').read()[-3000:])
print(json.load(open(W+'/fwd_3/meta.json')) if os.path.exists(W+'/fwd_3/meta.json') else None)
```