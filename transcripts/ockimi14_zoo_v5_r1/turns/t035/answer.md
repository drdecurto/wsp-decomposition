```python
import os, json, glob, numpy as np, torch, pandas as pd
work=os.getcwd()
print('edited', edited())
for n in edited():
 d=load(n)-load_original(n); w=load_original(n)
 print(n, tuple(w.shape), 'delta',float(d.norm()),'rel',float(d.norm()/w.norm()))
print('ZOO')
for k,v in ZOO_INFO.items(): print(k, v.get('description',v))
print('\nGENERATION FILES')
for f in sorted(glob.glob(work+'/gen_*.jsonl')):
 rows=[json.loads(x) for x in open(f)]
 print(os.path.basename(f),len(rows),'keys',list(rows[0])[:12])
 if 'correct' in rows[0]: print('acc',np.mean([r['correct'] for r in rows]))
 elif 'grade' in rows[0]: print('grades',pd.Series([str(r['grade']) for r in rows]).value_counts().head().to_dict())
```