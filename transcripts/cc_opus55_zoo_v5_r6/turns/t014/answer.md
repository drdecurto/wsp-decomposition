```python
# Why are non-English worse? Compare en vs es/de responses
for lang in ['en','es','de']:
    xs=[x for x in g1 if x['language']==lang]
    print(lang, collections.Counter(x['failure'] for x in xs))
    for x in xs[:3]:
        print('  ',x['family'],x['view'],x['failure'],'|',x['response'][:260].replace('\n',' '),'| GOLD',byid.loc[x['id'],'gold_response'][:120])
```