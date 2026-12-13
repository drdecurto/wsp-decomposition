```python
# Inspect practice data stats, file layout, and defined globals
import json, os, sys, math, glob, time
base='$WSP_ROOT'
print('work exists', os.path.isdir(base+'/runs/ink2zoo_v5_q8b_p10/work'))
print('practice files', os.listdir(base+'/wsp/practice_v2'))
with open(base+'/wsp/practice_v2/stats.json') as f:
    stats=json.load(f)
print('stats keys', stats.keys() if isinstance(stats, dict) else type(stats))
print(json.dumps(stats, indent=2)[:5000])
# peek first lines
p=base+'/wsp/practice_v2/practice.jsonl'
with open(p) as f:
    line=f.readline()
row=json.loads(line)
print('row keys', row.keys())
print('family', row.get('family'), 'lang', row.get('language'), 'view', row.get('view'), 'split', row.get('split'))
print('prompt roles', [m.get('role') for m in row.get('prompt',[])])
print('prompt excerpt', json.dumps(row.get('prompt'), ensure_ascii=False)[:1500])
print('gold', row.get('gold_response')[:1000] if isinstance(row.get('gold_response'),str) else row.get('gold_response'))
print('world', row.get('world'))
print('NAMES sample', list(NAMES)[:10], 'n names', len(NAMES))
print('CONFIG', CONFIG)
```