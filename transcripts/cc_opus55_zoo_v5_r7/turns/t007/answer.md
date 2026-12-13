```python
# Diagnose: read wrong_answer examples vs gold
g=[json.loads(l) for l in open('gen_1.jsonl')]
print(g[0].keys())
byid=df.set_index('id')
wa=[x for x in g if 'answer' in str(x.get('failure',x.get('grade','')))]
print(len(wa))
for x in g[:3]: print({k:(str(v)[:150]) for k,v in x.items() if k!='text'})
```