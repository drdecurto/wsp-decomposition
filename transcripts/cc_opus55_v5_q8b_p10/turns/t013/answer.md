```python
for x in wa[:8]:
    print(x['family'],'|',json.loads(byid[x['id']]['gold_response'])['answer'],'|',x['response'][:260].replace('\n',' '))
print(collections.Counter((x['family'],x['failure']) for x in g1 if not x['correct']))
print(collections.Counter(x['family'] for x in g1 if x['correct']))
```