```python
# Inspect tf5 probe texts to understand what contexts the fwd_5 measurements used (esp. fact_missing and vstart).
import json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
T5=json.load(open(W+'/tf5_texts.json')); M5=json.load(open(W+'/tf5_meta.json'))
print(len(T5), len(M5))
tags={}
for m in M5: tags.setdefault(m.get('tag'),[]).append(m)
print({k:len(v) for k,v in tags.items()})
# show one fact_missing text tail and one vstart text tail
for tg in ['fact_missing','vstart_A','intpart','fact_present']:
    idx=[i for i,m in enumerate(M5) if m.get('tag')==tg][:2]
    for i in idx:
        print('=====',tg, M5[i])
        print(repr(T5[i][-260:]))
```