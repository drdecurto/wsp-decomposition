```python
# Hypothesis: wrong_answer dominates; inspect what kind (format of rationals? arithmetic?)
g=[json.loads(l) for l in open('gen_1.jsonl')]
print(g[0].keys())
byid=df.set_index('id')
wa=[x for x in g if 'wrong_answer' in str(x.get('failure',x.get('grade','')))]
print(len(wa))
for x in wa[:8]:
    r=byid.loc[x['id']]
    print(r.family, r.view, r.language,'\nGEN:',x.get('text',x.get('completion',''))[:350],'\nGOLD:',r.gold_response[:250],'\n')
```