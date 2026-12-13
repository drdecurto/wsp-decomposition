```python
import json, collections
gold={r['id']: r for r in [json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]}
rows=[json.loads(l) for l in open('gen_1.jsonl')]
# breakdown of wrong_facts: how many are "?" vs null mismatch
qmark=0; other=0
for r in rows:
    if r['failure']!='wrong_facts': continue
    try: p=json.loads(r['response'])
    except: other+=1; continue
    g=json.loads(gold[r['id']]['gold_response'])
    pf=p.get('facts',{}); gf=g.get('facts',{})
    isq=False
    for k,v in gf.items():
        if v is None and pf.get(k)=='?': isq=True
    if isq: qmark+=1
    else: other+=1
print('wrong_facts where model put ? for missing:', qmark, 'other:', other)
# check facts mismatch when not boundary
nf_by_view=collections.Counter(r['view'] for r in rows if r['failure']=='wrong_facts')
print(nf_by_view)
```