```python
# Inspect all baseline failure modes and gold/output schema differences, prioritizing transferable mechanisms.
import json, os, re, numpy as np, pandas as pd
from collections import Counter,defaultdict
W='$WSP_ROOT/wsp/runs/ockimi_del_v5/work'
rows=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
byid={r['id']:r for r in rows}
g1=[json.loads(x) for x in open(W+'/gen_1.jsonl')]
def parsegold(r):
    g=byid[r['id']]['gold_response']
    return json.loads(g) if isinstance(g,str) else g
def tryjson(s):
    try:return json.loads(s)
    except:return {}
# failure by family/view/language and response/gold types
for key in ['family','view','language']:
    print('\n',key)
    tab=[]
    for k,grp in pd.DataFrame(g1).groupby(key):
        rr=grp.to_dict('records'); tab.append((k,len(rr),sum(x['correct'] for x in rr),Counter(x['failure'] or 'correct' for x in rr)))
    for x in tab:print(x)
# facts mismatches exact details
fc=Counter(); ex=defaultdict(list)
for r in g1:
    if r['correct']:continue
    o=tryjson(r['response']); g=parsegold(r)
    if r['failure']=='wrong_facts':
        of=o.get('facts',{}); gf=g.get('facts',{})
        for k in set(of)|set(gf):
            if of.get(k)!=gf.get(k):
                typ=('missing_key' if k not in of else 'extra_key' if k not in gf else
                     'null_vs_q' if (of.get(k)=='?' and gf.get(k) is None) else
                     'q_vs_null' if (of.get(k) is None and gf.get(k)=='?') else
                     'numeric_vs_string' if str(of.get(k))==str(gf.get(k)) else 'value')
                fc[(r['family'],k,typ)]+=1
                if len(ex[(r['family'],k,typ)])<2:ex[(r['family'],k,typ)].append((r['id'],of.get(k),gf.get(k)))
print('\nFACT MISMATCHES')
for k,v in fc.most_common(40):print(v,k,ex[k])
# output status/answer structure and gold answer exact relation
print('\nWrong answer examples by family')
for fam in sorted(set(r['family'] for r in g1)):
    rr=[r for r in g1 if r['family']==fam and r['failure']=='wrong_answer']
    print('\nFAM',fam,'n',len(rr))
    for r in rr[:4]:
        print(r['language'],r['view'],'gold',parsegold(r).get('answer'),'out',tryjson(r['response']).get('answer'),'txt',r['response'][-220:].replace('\n',' '))
```