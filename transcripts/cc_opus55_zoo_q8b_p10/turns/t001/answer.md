```python
# Setup check: look at notes, practice stats, zoo info
import os, json
W='runs/cc_opus55_zoo_q8b_p10/work'
print(os.listdir(W))
if os.path.exists(W+'/notes.md'): print(open(W+'/notes.md').read()[:3000])
st=json.load(open('$WSP_ROOT/wsp/practice/stats.json'))
print(json.dumps(st)[:1500])
for a in ADAPTERS: print(a, ZOO_INFO[a]['description'][:200])
```