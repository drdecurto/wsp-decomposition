```python
# Inspect gen_1.jsonl header and a sample; list .kq files
import os, json
W = '$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
with open(W+'/gen_1.jsonl') as f:
    lines = f.readlines()
print(len(lines))
d = json.loads(lines[0])
print(list(d.keys()))
for k,v in d.items():
    s = str(v)
    print(k, ':', s[:300])
```