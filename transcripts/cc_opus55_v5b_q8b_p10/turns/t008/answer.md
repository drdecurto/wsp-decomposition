```python
# Inspect wrong_answer failures: what form are answers in?
g=[json.loads(l) for l in open('gen_1.jsonl')]
print(g[0].keys())
gd=df.set_index('id')
from collections import Counter
fc=Counter()
for x in g[:400]:
    if x.get('correct'): continue
    fc[x.get('failure') or str(x.get('grade'))[:60]]+=1
print(fc.most_common(10))
k=0
for x in g:
    if not x.get('correct') and k<6:
        k+=1; print('---',x['id'],gd.loc[x['id']].family, gd.loc[x['id']].view); print(x.get('text', x.get('completion',''))[:350]); print('GOLD',gd.loc[x['id']].gold_response[:250])
```