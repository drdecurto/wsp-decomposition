```python
# Hypothesis: first inspect notes (if any), practice stats and data structure to plan diagnosis.
import os, json, collections
W='runs/cc_opus55_q8b_p10/work'
os.makedirs(W,exist_ok=True)
print(open(f'{W}/notes.md').read() if os.path.exists(f'{W}/notes.md') else 'no notes')
print(os.listdir(W))
P='$WSP_ROOT/wsp/practice'
rows=[json.loads(l) for l in open(f'{P}/practice.jsonl')]
print(len(rows), rows[0].keys())
print(json.dumps(json.load(open(f'{P}/stats.json')))[:1500])
r=rows[0]
for m in r['prompt']: print(m['role'], m['content'][:1200]); print('---')
print(r['gold_response'][:600]); print(r['world'])
```