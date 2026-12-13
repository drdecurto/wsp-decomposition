```python
# FIX: use row from g1 (has expected_status) for the samples; re-run remaining parts quickly
import json, collections, re
import numpy as np
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b151'.replace('151','10/work') if False else '$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
# wrong_facts anatomy
wf=[r for r in g1 if r['failure']=='wrong_facts']
print('wrong_facts n=',len(wf))
cnt=collections.Counter()
for r in wf:
    gold=json.loads(byid[r['id']]['gold_response'])
    try: m=json.loads(r['response'])
    except Exception: cnt['unparseable']+=1; continue
    gf=gold['facts']; mf=m.get('facts')
    if not isinstance(mf,dict): cnt['facts_not_dict']+=1; continue
    if set(gf.keys())!=set(mf.keys()): cnt['keys_diff']+=1; continue
    for k in gf:
        if gf[k] is None and mf[k] is None: continue
        if gf[k] is None or mf[k] None if False else (mf[k] is None):
            cnt['null_mismatch:'+k]+=1
        elif str(gf[k])!=str(mf[k]):
            # numeric compare
            try: same = Fraction(str(gf[k]))==Fraction(str(mf[k]))
            except Exception: same=False
            cnt['val_diff:'+k if not same else 'val_format:'+k]+=1
cnt.most_common(20)
```