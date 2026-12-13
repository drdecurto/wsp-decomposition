```python
# Reorient: list work folder, check latest forward results and the current edit
import os, json, glob
W='runs/cc_opus55_v4_q8b_p10/work'
print(sorted(os.listdir(W)))
print(open(W+'/notes.md').read()[-2500:])
for f in sorted(glob.glob(W+'/gen_*'))+sorted(glob.glob(W+'/fwd_*')):
    print(f, os.path.getsize(f) if os.path.isfile(f) else 'dir')
print(edited())
```