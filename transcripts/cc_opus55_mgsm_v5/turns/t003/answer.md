```python
# Hypothesis: cwd is the work folder itself; inspect it and the data.
import json, collections
W=os.getcwd()
print(os.listdir(W))
if os.path.exists(W+'/notes.md'): print(open(W+'/notes.md').read()[:3000])
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_mgsm/practice.jsonl')]
print(len(rows), collections.Counter(r['split'] for r in rows))
print(json.dumps(rows[0],ensure_ascii=False)[:1200])
print(open('$WSP_ROOT/wsp/practice_mgsm/stats.json').read()[:1500])
print(edited())
```