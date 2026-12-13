```python
# Hypothesis: wrong_answer is mostly a format issue (decimals vs rational strings) rather than math errors; inspect.
G=[json.loads(l) for l in open('gen_1.jsonl')]
print(G[0].keys())
gold=dict(zip(df.id,df.gold_response))
k=0
for g in G:
    if 'answer' in str(g.get('failure',g.get('grade',''))) or not g.get('correct',True):
        print('---',g['id'][:40], str({kk:g[kk] for kk in g if kk not in('text','completion','response')})[:200])
        txt=g.get('text') or g.get('completion') or g.get('response')
        print('OUT:',txt[:350].replace('\n',' ')); print('GOLD:',gold[g['id']][:250]); k+=1
    if k>=6: break
```