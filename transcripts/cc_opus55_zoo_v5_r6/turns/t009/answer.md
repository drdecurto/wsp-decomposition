```python
# Show wrong_answer examples by family with gold answer
fails=[x for x in g1 if x['failure']=='wrong_answer']
print(collections.Counter(x['family'] for x in fails), collections.Counter(x['family'] for x in g1))
def ans(s):
    try: return json.loads(s)['answer']
    except Exception as e: return 'ERR'
for fam in ['rate','mean','affine','energy','product','variance']:
    for x in [f for f in fails if f['family']==fam][:2]:
        print(fam, x['language'], 'MODEL', ans(x['response'])if x['response'].strip().startswith('{') else x['response'][:150], '| GOLD', ans(byid.loc[x['id'],'gold_response']))
```