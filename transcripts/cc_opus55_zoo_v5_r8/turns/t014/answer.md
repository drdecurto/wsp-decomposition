```python
# Diagnose: read original failures (wrong_answer) — what kind of answer errors?
G=[json.loads(l) for l in open('gen_1_original.jsonl')]
print(G[0].keys())
wa=[g for g in G if g.get('failure')=='wrong_answer' or 'wrong_answer' in str(g.get('grade',''))]
print(len(wa))
for g in wa[:6]:
    r=byid[g['id']]; print(r['family'],r['language'],r['view']); print('OUT',str(g.get('text', g.get('completion')))[:400]); print('GOLD',r['gold_response'][:250]); print()
```