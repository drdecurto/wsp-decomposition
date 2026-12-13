```python
# Hypothesis: none yet — orient: check notes, data stats, zoo descriptions.
import os, json
W='runs/cc_opus55_zoo_v5_r4/work'
print(open(f'{W}/notes.md').read()[:3000] if os.path.exists(f'{W}/notes.md') else 'no notes')
print(os.listdir(W))
st=json.load(open('$WSP_ROOT/wsp/practice_v2/stats.json'))
print(json.dumps(st)[:1500])
for a in ADAPTERS: print(a, ZOO_INFO[a]['description'][:200])
print(edited())
```