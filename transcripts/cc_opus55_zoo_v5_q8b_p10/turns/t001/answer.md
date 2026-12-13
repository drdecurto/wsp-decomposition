```python
# Setup check: read notes if any, list zoo, practice stats
import os, json
W='runs/cc_opus55_zoo_v5_q8b_p10/work'
print(os.listdir(W))
if os.path.exists(W+'/notes.md'): print(open(W+'/notes.md').read()[:3000])
print(ADAPTERS)
for a in ADAPTERS: print(a, ZOO_INFO[a]['description'][:200])
print(json.load(open('$WSP_ROOT/wsp/practice_v2/stats.json')).keys())
```