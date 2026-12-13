```python
# Transfer families: do boundary rows have null facts and the same '?' instruction?
tc=[r for r in rows if r['split']=='transfer_check']
tb=[r for r in tc if r['view']=='boundary']
print(len(tc), len(tb), collections.Counter(json.loads(r['gold_response'])['status'] for r in tb))
print(sum('shown as ?' in r['prompt'][0]['content'] for r in tc)/len(tc), sum('shown as ?' in r['prompt'][0]['content'] for r in prac)/len(prac))
print(sum(any(v is None for v in json.loads(r['gold_response'])['facts'].values()) for r in tb))
```