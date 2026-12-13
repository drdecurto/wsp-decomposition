```python
# Inspect diagnosis: gen_1 failures, gen_2 (prompt variant?), diag1, tf meta
g1=pd.DataFrame([json.loads(l) for l in open(W+'/gen_1.jsonl')])
print(g1.correct.mean(), g1.failure.value_counts().to_dict())
print(g1.groupby('view').correct.mean().round(2).to_dict())
print(g1.groupby('family').correct.mean().round(2).to_dict())
g2_=pd.DataFrame([json.loads(l) for l in open(W+'/gen_2.jsonl')])
print('gen2',g2_.correct.mean(), g2_.failure.value_counts().to_dict())
print(str(json.load(open(W+'/diag1.json')))[:1500])
print(str(json.load(open(W+'/tf1_meta.json')))[:600])
print(json.load(open(W+'/fwd_4/meta.json')).keys())
print(str(json.load(open(W+'/p2_prompts.json'))[0])[-600:])
```