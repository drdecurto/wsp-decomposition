```python
# FIX SYNTAX: wrong_facts anatomy done cleanly
import json, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
wf=[r for r in g1 if r['failure']=='wrong_facts']
print('wrong_facts n=',len(wf))
cnt=collections.Counter(); samples=[]
for r in wf:
    gold=json.loads(byid[r['id']]['gold_response'])
    try: m=json.loads(r['response'])
    except Exception: cnt['unparseable']+=1; continue
    gf=gold['facts']; mf=m.get('facts')
    if not isinstance(mf,dict): cnt['facts_not_dict']+=1; continue
    if set(gf.keys())!=set(mf.keys()): cnt['keys_diff']+=1; continue
    for k in gf:
        g= gf[k]; mm=mf[k]
        if g is None and mm is None: continue
        if (g is None) != (mm is None):
            cnt['null_mismatch']+=1
            if len(samples)<6: samples.append((k,g,mm,r['view']))
        elif str(g)!=str(mm):
            try: same = Fraction(str(g))==Fraction(str(mm))
            except Exception: same=False
            if same: cnt['val_format']+=1
            else:
                cnt['val_diff']+=1
                if len(samples)<6: samples.append((k,g,mm,r['view']))
print(cnt.most_common())
print('samples (key, gold, model, view):', samples)
```