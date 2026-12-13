```python
# cwd is the work dir
W='.'
print(edited(), os.listdir('edited'))
rows=[json.loads(l) for l in open(P+'/practice.jsonl')]
print(len(rows)); r=rows[0]; print({k:(str(v)[:400]) for k,v in r.items()})
print(collections.Counter((x['split'],x['family']) for x in rows))
```