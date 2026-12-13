```python
# Boundary failures: what does the model write in place of the missing (null) fact, and what status?
bd=g1[g1.view=='boundary']
from collections import Counter
vals=Counter(); stc=Counter()
for _,r in bd.iterrows():
    gr_=json.loads(gold_by_id[r.id])
    miss=[k for k,v in gr_['facts'].items() if v is None]
    try: o=json.loads(r.response)
    except Exception: continue
    stc[(gr_['status'],o.get('status'))]+=1
    for k in miss:
        vals[repr(o.get('facts',{}).get(k,'<absent>'))[:30]]+=1
print('status (gold,model):', dict(stc))
print('missing-fact values:', vals.most_common(15))
```