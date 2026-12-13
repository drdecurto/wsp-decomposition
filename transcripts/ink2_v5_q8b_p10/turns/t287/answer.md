```python
import os, json
from collections import Counter
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
idmap = {}
with open(prac) as f:
    for l in f:
        r = json.loads(l); idmap[r["id"]] = r
n_cases=0; agree=0
examples=[]
for line in open(prac):
    r = json.loads(line)
    if r['family']!='mean': continue
    gold = json.loads(r['gold_response'])
    wa = gold['facts'].get('weight_a'); wb = gold['facts'].get('weight_b')
    try:
        wa=float(wa); wb=float(wb)
    except: continue
    if wa==0 and wb>0:
        n_cases+=1
        if gold['status']=='solved': agree+=1
        if len(examples)<3: examples.append((r['id'], r['view'], r['language'], gold['status'], gold['answer']))
print("weight_a=0 & solved", agree, "/", n_cases)
for e in examples: print(e)
# check all mean gold: what does gold do when weight_a=0? maybe weight_a=0 means ignore a
```