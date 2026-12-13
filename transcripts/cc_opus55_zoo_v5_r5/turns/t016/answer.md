```python
# Hypothesis: check how responses begin and what invalid_json looks like in pass 2
g2=[json.loads(l) for l in open('gen_2.jsonl')]
from collections import Counter
def firstkey(s):
    m=re.search(r'"(\w+)"',s); return m.group(1) if m else None
print('p1',Counter(firstkey(x['response']) for x in g).most_common(5))
print('p2',Counter(firstkey(x['response']) for x in g2).most_common(5))
d2=pd.DataFrame(g2); d2['fk']=[firstkey(x['response']) for x in g2]
print(d2.groupby('fk').correct.agg(['mean','size']))
for x in [x for x in g2 if x['failure']=='invalid_json'][:3]: print(repr(x['response'][:300]),'\n')
```