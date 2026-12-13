```python
# Hypothesis: existing notes/artifacts and zoo metadata identify the three v2_mined seeds and the saved edit construction.
import os, json, glob
print('cwd', os.getcwd())
print('work files', glob.glob('runs/rebuild_kv5/work/*')[:50])
print('edited', edited())
print('adapters', ADAPTERS)
print('zoo info', json.dumps(ZOO_INFO, indent=2)[:9000])
for p in ['runs/rebuild_kv5/work/notes.md','$WSP_ROOT/wsp/practice_v2/stats.json']:
    if os.path.exists(p):
        print('\nFILE',p)
        print(open(p).read()[:9000])
```