```python
# Check whether PRACTICE matches the described practice_v2 dataset (25,831 rows, splits)
rows=[json.loads(l) for l in open(PRACTICE+'/practice.jsonl')]
print(len(rows)); r=rows[0]; print({k:(str(v)[:300]) for k,v in r.items()})
print(collections.Counter((x.get('split'),x['family']) for x in rows))
print(json.dumps(json.load(open(PRACTICE+'/stats.json')))[:800])
```