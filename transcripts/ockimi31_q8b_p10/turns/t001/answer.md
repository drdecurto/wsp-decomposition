```python
import os, json, glob, numpy as np, pandas as pd, torch, textwrap, collections, math
base='$WSP_ROOT'
work=base+'/runs/ockimi31_q8b_p10/work'
os.makedirs(work,exist_ok=True)
print('NAMES',len(NAMES),NAMES[:12])
print('CONFIG',CONFIG)
print('work',os.listdir(work))
print(open(base+'/wsp/practice/stats.json').read()[:5000])
rows=[json.loads(x) for x in open(base+'/wsp/practice/practice.jsonl')]
print('rows',len(rows)); print(rows[0].keys()); print(json.dumps(rows[0],ensure_ascii=False)[:4000])
```