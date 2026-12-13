```python
# Load practice data and gen_1 results; summarize failures
import json, os, glob
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
rows = [json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
print('practice rows:', len(rows))
by_id = {r['id']: r for r in rows}
gen = [json.loads(l) for l in open(work+'/gen_1.jsonl')]
print('gen rows:', len(gen), list(gen[0].keys()))
print(json.dumps(gen[0], indent=1)[:1500])
```