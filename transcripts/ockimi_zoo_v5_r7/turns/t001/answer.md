```python
# Hypothesis: inspect the data contract, available zoo adaptations, and saved state before choosing a failure mechanism.
import os, json, glob, collections, numpy as np, torch, pandas as pd
BASE='$WSP_ROOT/models/Qwen3-8B'
PR='$WSP_ROOT/wsp/practice_v2'
ZOO='$WSP_ROOT/wsp/zoo8b'
WORK='runs/ockimi_zoo_v5_r7/work'
print('CONFIG', CONFIG)
print('N tensors',len(NAMES),'first',NAMES[:12])
print('work files',glob.glob(WORK+'/*')[:20])
print('stats',json.load(open(PR+'/stats.json')))
print('zoo descriptions:')
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
rows=[json.loads(x) for x in open(PR+'/practice.jsonl')]
print('rows',len(rows),'keys',rows[0].keys())
print('splits/families',collections.Counter((r['split'],r['family']) for r in rows))
print('views/langs',collections.Counter(r['view'] for r in rows),collections.Counter(r['language'] for r in rows))
for r in rows[:2]:
    print('\nEXAMPLE',r['id'],r['group_id'],r['family'],r['language'],r['view'])
    print(json.dumps(r['prompt'],ensure_ascii=False)[:1200])
    print('world',r['world'])
    print('gold',r['gold_response'])
print('edited now',edited())
```