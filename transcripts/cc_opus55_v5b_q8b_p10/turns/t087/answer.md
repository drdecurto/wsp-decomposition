```python
# Inspect wrong_schema cases at s1.5 and r->w cases
O={json.loads(l)['id']:json.loads(l) for l in open('gen_10_original.jsonl')}
E={json.loads(l)['id']:json.loads(l) for l in open('gen_10_s1.5.jsonl')}
print(collections.Counter(order(r) for r in E.values()).most_common(5))
ws=[r for r in E.values() if r['failure']=='wrong_schema']
print(collections.Counter(r['view'] for r in ws)); print(ws[0]['response'][-250:])
rw=[i for i in O if O[i]['correct'] and not E[i]['correct']]; print(collections.Counter((O[i]['view'],E[i]['failure']) for i in rw))
```