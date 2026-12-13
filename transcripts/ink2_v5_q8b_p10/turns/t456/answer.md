```python
import json, numpy as np
rows={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r['split']=='practice':
            rows[r['id']]=r
print(len(rows))
ids=[it['id'] for it in json.load(open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/tf_items.json'))]
print(len(ids), ids[:3])
print(rows[ids[0]]['gold_response'][:300])
```