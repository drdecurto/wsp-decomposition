```python
# Write sweep problem file: all 100 ru practice + 28 non-ru (diag) rows
P=[json.loads(l) for l in open(f'{PRACTICE}/practice.jsonl')] if os.path.isdir(str(PRACTICE)) else [json.loads(l) for l in open(PRACTICE)]
pr=[x for x in P if x['split']=='practice']
ruids=[x['id'] for x in pr if x['language']=='ru']
rng=np.random.default_rng(0)
oth=[x['id'] for x in pr if x['language']!='ru']
sw_ids=ruids+list(rng.choice(oth,28,replace=False))
json.dump(sw_ids,open('sweep1_ids.json','w')); len(sw_ids)
```