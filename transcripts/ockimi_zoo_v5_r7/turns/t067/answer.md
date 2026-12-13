```python
# Verify the prepared 512-row confirmation set is disjoint from every tuning/teacher-forced ID and uses only held-out instances.
from pathlib import Path
import json, os
roots=[Path('$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r7/work'),Path('$WSP_ROOT/runs/ockimi_zoo_v5_r7/work'),Path('runs/ockimi_zoo_v5_r7/work')]
for p in roots:
    print(str(p),p.exists(), [x.name for x in p.glob('*splits*')] if p.exists() else [])
work=next(p for p in roots if (p/'final_holdout_ids.json').exists())
print('selected work',work)
hold_ids=json.loads((work/'final_holdout_ids.json').read_text())
row_by_id={r['id']:r for r in rows}
all_hold_groups=set(json.loads((work/'group_splits.json').read_text())['hold']) if (work/'group_splits.json').exists() else None
used=set()
for fn in ['baseline_ids.json','sweep128_ids.json','tf_hold_ids.json']:
    p=work/fn
    if p.exists(): used |= set(json.loads(p.read_text()))
print('n/unique',len(hold_ids),len(set(hold_ids)),'overlap used',len(set(hold_ids)&used),'groups',len({row_by_id[i]['group_id'] for i in hold_ids}))
print('only held-out groups',all(row_by_id[i]['group_id'] in all_hold_groups for i in hold_ids) if all_hold_groups is not None else 'split file elsewhere')
from collections import Counter
print('languages',dict(Counter(row_by_id[i]['language'] for i in hold_ids)))
print('views',dict(Counter(row_by_id[i]['view'] for i in hold_ids)))
print('families',dict(Counter(row_by_id[i]['family'] for i in hold_ids)))
print('current edit',edited())
```