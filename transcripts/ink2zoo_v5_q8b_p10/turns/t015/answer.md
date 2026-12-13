```python
# Analyze generation failures and compare to gold
import json, collections, os
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
rows=[json.loads(l) for l in open(work+'/gen_1.jsonl')]
print(rows[0].keys())
print(json.dumps(rows[0], ensure_ascii=False)[:3000])
```