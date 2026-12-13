```python
# How do correct responses write answers? (fraction forms, reduced vs unreduced)
for x in [x for x in g1 if x['correct'] and x['family'] in('rate','energy')][:8]:
    print(x['family'],json.loads(byid[x['id']]['gold_response'])['answer'],'|',json.loads(x['response'])['answer'])
for x in [x for x in g1 if x['family']=='affine'][:3]:
    print(byid[x['id']]['prompt'][-400:],'\nGOLD',byid[x['id']]['gold_response'][:200])
```