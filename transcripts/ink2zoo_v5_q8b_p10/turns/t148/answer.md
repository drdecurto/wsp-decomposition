```python
# Inspect previous generation run and diag ids to reconstruct state.
import os, json
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
print(open(work+'/diag_ids.json').read()[:500])
p=work+'/gen_1.jsonl'
rows=[json.loads(l) for l in open(p)]
print(len(rows), list(rows[0].keys()))
print(json.dumps(rows[0], indent=1)[:1500])
```