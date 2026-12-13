```python
# Start: inspect workspace, notes, and data stats
import os, json
W='runs/cc_opus55_v5b_q8b_p10/work'
print(os.listdir(W))
if os.path.exists(W+'/notes.md'): print(open(W+'/notes.md').read()[:3000])
st=json.load(open('$WSP_ROOT/wsp/practice_v2/stats.json'))
print(json.dumps(st)[:1500])
```