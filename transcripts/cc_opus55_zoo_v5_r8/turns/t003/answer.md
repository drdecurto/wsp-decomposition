```python
# cwd is the work folder itself
W='.'
print(os.listdir(W))
P='$WSP_ROOT/wsp/practice_v2'
rows=[json.loads(l) for l in open(f'{P}/practice.jsonl')]
print(len(rows), collections.Counter(r['split'] for r in rows))
print(json.dumps(json.load(open(f'{P}/stats.json')))[:1200])
for a in ADAPTERS: print(a, ZOO_INFO[a]['description'][:200])
print(edited())
```