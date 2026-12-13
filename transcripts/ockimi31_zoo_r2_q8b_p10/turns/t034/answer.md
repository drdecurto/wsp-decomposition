```python
# Quantify headroom on untouched confirmation groups and inspect the eight distributed components.
import json, collections, numpy as np, pandas as pd, os
meta=json.load(open(work+'/edit4_distributed_meta.json'))
print(pd.DataFrame(meta).to_string(index=False))
rows1=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
confirm_groups=set(json.load(open(work+'/panel_confirm.json')))
dev_groups=set(json.load(open(work+'/split_groups.json'))['dev'])
print('group counts',len(confirm_groups),len(dev_groups))
conf=[r for r in rows1 if r['group_id'] in confirm_groups]
print('confirm rows',len(conf),'acc',np.mean([r['correct'] for r in conf]),collections.Counter(r['failure'] for r in conf))
print('confirm by view',pd.DataFrame(conf).groupby('view').correct.agg(['mean','count']).to_string())
print('confirm by family',pd.DataFrame(conf).groupby('family').correct.agg(['mean','count']).to_string())
# Formatting-fixable baseline failures: valid solved status but decimal answers; missing marker facts.
def parse(r):
    try:return json.loads(r['response'])
    except:return None
stats=collections.Counter()
for r in rows1:
    x=parse(r)
    if not x: continue
    if r['view']=='boundary' and isinstance(x.get('facts'),dict) and any(v=='?' for v in x['facts'].values()):stats['boundary_question_fact']+=1
    if r['failure']=='wrong_answer' and any(isinstance(v,str) and '.' in v for v in (x.get('answer') or {}).values()):stats['decimal_wrong_answer']+=1
    if r['failure']=='wrong_status':stats['wrong_status']+=1
print('all panel mechanisms',stats)
# Compare correct transitions at a4 by original failure and view
print(pd.DataFrame([{'view':r['view'],'ofail':r['failure'],'fix':g4[r['id']]['correct'] and not r['correct'],'break':r['correct'] and not g4[r['id']]['correct'],'cut4':g4[r['id']]['failure']=='cut_at_max_tokens'} for r in g0.values()]).groupby('view')[['fix','break','cut4']].sum())
```