```python
# Summarize gen_6 sweep accuracy & failure modes per strength
import collections
def summ(f):
    rows=[json.loads(l) for l in open(f)]
    r0=rows[0]
    return rows
r=summ(W+'/gen_6_original.jsonl'); print(list(r[0].keys()))
for s in ['original','s0.5','s1','s2']:
    rows=summ(W+f'/gen_6_{s}.jsonl')
    acc=sum(bool(x.get('correct')) for x in rows)/len(rows)
    fail=collections.Counter(x.get('failure') or x.get('reason') for x in rows)
    print(s,len(rows),round(acc,3),fail.most_common(6))
```