```python
# Load generation results and failure examples for deeper analysis
import json, os, collections
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
rows = [json.loads(l) for l in open(os.path.join(wd, 'gen_1.jsonl'))]
print(len(rows), list(rows[0].keys()))
print({k: rows[0].get(k) for k in rows[0] if k not in ('prompt','text')} if len(rows) else '')
```