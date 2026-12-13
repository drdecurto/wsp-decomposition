```python
# Inspect wrong_facts and wrong_status failures
for f in ['wrong_facts','wrong_status']:
    xs=[x for x in g if x['failure']==f]
    print(f, pd.Series([x['view'] for x in xs]).value_counts().to_dict(), pd.Series([x['family'] for x in xs]).value_counts().to_dict())
    for x in xs[:4]:
        gold=json.loads(byid.loc[x['id'],'gold_response']); r=parse(x['response'])
        print('  G',gold['facts'],gold['status']); print('  M',r and r.get('facts'), r and r.get('status'))
```