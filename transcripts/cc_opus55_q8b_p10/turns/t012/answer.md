```python
# Hypothesis (retry): crosstab answer format vs failure.
gd['f']=gd.fmts.map(lambda t:'+'.join(t) or '-'); gd['gf']=gd.goldfmt.map(lambda t:'+'.join(t)) if 'goldfmt' in gd else None
gd['gf']=gd.id.map(lambda i: '+'.join(sorted(set(fmt(v) for v in json.loads(byid.loc[i].gold_response)['answer'].values()))) or '-')
print(pd.crosstab(gd.f, gd.failure.astype(str)).to_string())
print(pd.crosstab(gd.gf, gd.f).to_string())
print('numbers unquoted:', gd.response.str.contains(r'"(?:a|x|b)":\s*\d').mean())
```