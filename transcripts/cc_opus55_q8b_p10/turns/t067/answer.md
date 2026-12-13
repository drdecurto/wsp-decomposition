A concrete, repeated pattern stands out. On boundary problems the model writes "?" for the missing fact instead of null (26 cases). The 60 str-vs-str differences are mostly practice-only "units" conversions, which don't occur in the test. Next I'll break down boundary failures in the original and edited runs.

```python
# Boundary view breakdown: failures, status distribution, '?' usage, orig vs edited
for name,rows in [('orig',o),('edit',e)]:
    b=[r for r in rows if r['view']=='boundary']
    c=collections.Counter(r['failure'] for r in b)
    q=sum('"?"' in r['response'] for r in b)
    st=collections.Counter()
    for r in b:
        try: st[json.loads(r['response'])['status']]+=1
        except Exception: st['bad']+=1
    print(name,len(b),dict(c),'?:',q,dict(st))
b=[r for r in e if r['view']=='boundary' and r['failure']=='wrong_status'][:3]
for r in b: print(r['language'],r['response'][:300].replace('\n',' '))
```