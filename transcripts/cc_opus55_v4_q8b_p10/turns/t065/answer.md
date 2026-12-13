```python
# Break down sweep by view (boundary vs others) and failure types; check harm on non-boundary
import collections
O=rd('gen_4_original.jsonl')
for s in ['original','s1','s2','s3']:
    R=rd(f'gen_4_{s}.jsonl')
    byv=collections.defaultdict(list)
    for r in R: byv['boundary' if r['view']=='boundary' else 'other'].append(r['correct'])
    fc=collections.Counter(r['failure'] for r in R)
    w2r=sum((not o['correct']) and r['correct'] for o,r in zip(O,R)); r2w=sum(o['correct'] and not r['correct'] for o,r in zip(O,R))
    print(s,{k:(round(sum(v)/len(v),2),len(v)) for k,v in byv.items()},dict(fc),'w2r',w2r,'r2w',r2w)
```