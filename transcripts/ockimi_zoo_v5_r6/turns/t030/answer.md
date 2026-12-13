```python
# Search weight-space for components specialized to answer-before-facts serialization versus status/null handling.
# Use all gold responses as text statistics (allowed data analysis), and correlate training delta subspaces with token output features.
# First inspect gold formatting/order and practice failure costs if only answer/facts/status repaired.
gold_objs={r['id']:json.loads(r['gold_response']) for r in rows}
print('gold prefixes',collections.Counter(r['gold_response'][:25] for r in pr).most_common(5))
# Potential exact gains from generated model if answer were symbolic unreduced via world formulas are upper bounds only.
# Compute view/status distribution and baseline boundary outcomes.
for fam in sorted(set(r['family'] for r in pr)):
    c=collections.Counter()
    for r in pr:
        if r['family']==fam:c[(r['view'],json.loads(r['gold_response'])['status'])]+=1
    print(fam,c)
# Aggregate individual tensor reproducibility by semantic layer band and norm to find missing high leverage q/k/v/o.
for band in [(0,8),(8,16),(16,24),(24,30),(30,36)]:
    vals=[]
    for n,v in geo.items():
        l=int(n.split('.')[2])
        if band[0]<=l<band[1]: vals.append((v['cos_cross'],n))
    print('band',band,'top',[(n,round(c,3)) for c,n in sorted(vals,reverse=True)[:8]])
```
