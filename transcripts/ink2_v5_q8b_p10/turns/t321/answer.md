```python
import json
rows=[json.loads(l) for l in open('gen_1.jsonl')]
tf=json.load(open('tf_items.json'))
rmap={r['id']:r for r in rows}
# mean gold logprob per token
import numpy as np
tlp=np.load('fwd_2/token_logprobs.npy')
for i,t in enumerate(tf):
    row=tlp[i]; v=row[~np.isnan(row)]
    rmap[t['id']]['gold_lp']=v.sum()/len(v); rmap[t['id']]['gold_len']=len(v)+1
for r in rows[:5]:
    print(r['id'], r['failure'], round(r.get('gold_lp',-999),3))
# average gold lp by failure
from collections import defaultdict
agg=defaultdict(list)
for r in rows:
    if 'gold_lp' in r: agg[r['failure']].append(r['gold_lp'])
for k,v in agg.items(): print(k, len(v), round(sum(v)/len(v),4))
```