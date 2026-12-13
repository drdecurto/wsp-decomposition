```python
# load data
P='$WSP_ROOT/wsp/practice_v2'
rows=[json.loads(l) for l in open(P+'/practice.jsonl')]
print(len(rows)); r=rows[0]; print({k:(str(v)[:500]) for k,v in r.items()})
print(collections.Counter((x['split'],x['family']) for x in rows))
```