```python
# Orientation: check notes, data stats, zoo descriptions
import os, json, collections
W='runs/cc_opus55_zoo_v5_r8/work'
print(open(f'{W}/notes.md').read() if os.path.exists(f'{W}/notes.md') else 'no notes')
print(os.listdir(W))
P='$WSP_ROOT/wsp/practice_v2'
rows=[json.loads(l) for l in open(f'{P}/practice.jsonl')]
print(len(rows), collections.Counter(r['split'] for r in rows))
print(json.dumps(json.load(open(f'{P}/stats.json')))[:1500])
for a in ADAPTERS: print(a, ZOO_INFO[a]['description'][:200])
print(edited())
```