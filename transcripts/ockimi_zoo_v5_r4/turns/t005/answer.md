```python
# Read baseline generations: classify dominant answer failures by family/view/status and inspect representative excerpts.
gen=[json.loads(x) for x in open('gen_1.jsonl')]
print('gen keys',gen[0].keys())
for i in [0,1,2,3,4,5,10,20]:
    g=gen[i]; r=next(x for x in pr if x['id']==g['id'])
    print('\n',i,g['id'],r['family'],r['language'],r['view'],'grade', {k:v for k,v in g.items() if k not in ['text','id']})
    print('TEXT',g.get('text','')[:700].replace('\n',' '))
    print('GOLD',r['gold_response'][:500])
print('\ncounts by family/view')
print(pd.crosstab(pd.Series([next(x for x in pr if x['id']==g['id'])['family'] for g in gen]),pd.Series([g.get('correct') for g in gen])).to_string())
```