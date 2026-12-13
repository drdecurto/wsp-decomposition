```python
# Hypothesis: gen_1 shows baseline failure modes and effect of current edit (candA)
import collections
def summ(fn):
    R=[json.loads(l) for l in open(fn)]
    keys=collections.Counter()
    for r in R:
        keys.update([k for k in r.keys()])
    return R
Ro=summ('gen_1_original.jsonl'); Re=summ('gen_1_edited.jsonl')
print(len(Ro), list(Ro[0].keys()))
print({k:(str(v)[:150]) for k,v in Ro[0].items()})
```