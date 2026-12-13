```python
import json, numpy as np, torch, os, glob
pp=f'{base}/wsp/practice_v2/practice.jsonl'
rows=[]
with open(pp) as f:
    for line in f: rows.append(json.loads(line))
print('rows',len(rows),'keys',rows[0].keys())
for r in rows[:2]:
    print('\nID',r['id'],'group',r['group_id'],'family/lang/view',r['family'],r['language'],r['view'])
    print('prompt',json.dumps(r['prompt'],ensure_ascii=False)[:3500])
    print('gold',json.dumps(r['gold_response'],ensure_ascii=False)[:2000])
print('\nstats',open(f'{base}/wsp/practice_v2/stats.json').read()[:4000])
print('\nzoo',json.dumps(ZOO_INFO,ensure_ascii=False)[:5000])
print('\nadapters',ADAPTERS)
print('down shapes',[(l,tuple(load_original(f'model.layers.{l}.mlp.down_proj.weight').shape)) for l in [16,20,24,28]])
```