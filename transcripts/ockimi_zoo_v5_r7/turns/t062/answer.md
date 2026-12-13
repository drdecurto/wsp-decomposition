```python
# Recover the held-out group split and prior generation summaries so the last pass is a clean paired validation.
import os, json, glob
from pathlib import Path
print('cwd', os.getcwd())
print('group_splits', json.loads((work/'group_splits.json').read_text()))
bids = json.loads((work/'baseline_ids.json').read_text())
print('baseline ids type/len', type(bids), len(bids), 'first', bids[:3] if isinstance(bids,list) else list(bids)[:3])
for pattern in ['runs/ockimi_zoo_v5_r7/work/gen*', '$WSP_ROOT/runs/ockimi_zoo_v5_r7/work/gen*', 'runs/ockimi_zoo_v5_r7/work/fwd*']:
    fs=glob.glob(pattern)
    print(pattern, len(fs), fs[-5:])
practice_path='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
rows=[json.loads(x) for x in open(practice_path)]
print('rows',len(rows),'keys',list(rows[0]))
print('group count',len(set(r['group_id'] for r in rows)))
```