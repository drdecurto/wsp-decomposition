```python
# Diagnose: what do wrong_answer failures look like?
g=pd.read_json('gen_1.jsonl',lines=True); print(g.columns.tolist())
g=g.merge(d[['id','family','view','language']],on='id',how='left')
print(pd.crosstab(g.family,g.get('failure',g.columns[0])) if 'failure' in g else g.iloc[0].to_dict().keys())
```