```python
# Inspect wrong_answer failures: what does the model output vs gold
g1=[json.loads(l) for l in open('gen_1.jsonl')]
print(g1[0].keys())
byid=df.set_index('id')
import collections
c=collections.Counter()
for x in g1:
    print if False else None
ex=[x for x in g1 if not x.get('correct')][:0]
for x in g1[:1]: print({k:(str(v)[:200]) for k,v in x.items()})
```