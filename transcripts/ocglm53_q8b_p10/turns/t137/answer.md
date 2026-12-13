```python
# Inspect tf6_items.json (the 423 cascade+facts probe items built but not yet run) to see probe endpoints.
import json, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
IT=json.load(open(W+'/tf6_items.json'))
print(len(IT), sorted(IT[0].keys()))
print(collections.Counter(i['tag'] for i in IT))
for tg in ['cas_numstart','cas_numdone','cas_slash','cas_valdone','fact_nocolon','factpres_nocolon']:
    ex=[i for i in IT if i['tag']==tg][:2]
    for e in ex:
        print('=====',tg, {k:v for k,v in e.items() if k!='completion'})
        print('   compl:', repr(e['completion'][-130:]))
```