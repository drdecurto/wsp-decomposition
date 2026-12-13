```python
# Summarize pass-5 sweep (EDIT2 at strengths 1..4) from saved generations
import collections
def summ(f):
    rows=[json.loads(l) for l in open(f)]
    return rows
g5={k:summ(f'gen_5_{k}.jsonl') for k in ['original','s1','s2','s3','s4']}
print(g5['original'][0].keys())
for k,r in g5.items():
    acc=sum(x.get('correct',False) for x in r)/len(r)
    fails=collections.Counter(x.get('failure') or x.get('fail') for x in r)
    print(k,len(r),round(acc,3),dict(fails))
```