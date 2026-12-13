```python
# Explore .kq dir and sample_ids
import os, json
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
for root, dirs, files in os.walk(work+'/.kq'):
    print(root, dirs, files[:10])
print('sample_ids n=', len(json.load(open(work+'/sample_ids.json'))))
```