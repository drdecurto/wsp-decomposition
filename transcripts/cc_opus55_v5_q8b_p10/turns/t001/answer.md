```python
# Setup: check notes, data stats, and existing edits
import json, os, collections
W='runs/cc_opus55_v5_q8b_p10/work'
print(open(W+'/notes.md').read() if os.path.exists(W+'/notes.md') else 'no notes')
print(os.listdir(W)); print(edited())
P='$WSP_ROOT/wsp/practice_v2'
rows=[json.loads(l) for l in open(P+'/practice.jsonl')]
print(len(rows)); r=rows[0]; print({k:(str(v)[:300]) for k,v in r.items()})
print(collections.Counter((x['split'],x['family']) for x in rows))
```