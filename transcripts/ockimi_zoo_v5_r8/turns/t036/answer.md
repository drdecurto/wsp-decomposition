```python
# Resolve the apparent notes/results discrepancy for E4/E5 and inspect edit construction statistics before choosing a confirmation candidate.
for f in ['e4_spec.json','e5_spec.json']:
    print(f,open(f).read())
print('\nCROSS RECIPE KEYS')
cr=__import__('pickle').load(open('cross_recipe.pkl','rb'))
print(type(cr), cr.keys() if isinstance(cr,dict) else '')
print(str(cr)[:4000])
print('\nALIGNMENT KEYS')
al=__import__('pickle').load(open('alignment.pkl','rb'))
print(type(al), al.keys() if isinstance(al,dict) else '')
print(str(al)[:3000])
print('\nADAPTER STATS SAMPLE')
ast=__import__('pickle').load(open('adapter_stats.pkl','rb'))
print(type(ast), list(ast)[:10] if isinstance(ast,dict) else '')
print(str(ast)[:2500])
```