```python
import os, json, glob, numpy as np, pandas as pd, torch, collections, math
print('cwd',os.getcwd()); print('cwd files',os.listdir('.'))
print('root work candidates',glob.glob('runs/*')[:10],glob.glob('$WSP_ROOT/wsp/runs/*')[:5])
base='$WSP_ROOT'
rows=[json.loads(x) for x in open(base+'/wsp/practice/practice.jsonl')]
print('stats',open(base+'/wsp/practice/stats.json').read()[:4000])
print('rows',len(rows)); print(rows[0].keys()); print(json.dumps(rows[0],ensure_ascii=False)[:3500])
```