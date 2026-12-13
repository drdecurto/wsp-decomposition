The sweep sample includes `workrate`, which is a transfer_check family. I'll rebuild it from practice rows only, stratified by family and view, and reserve held-out group_ids for confirmation.

```python
# hypothesis: tuning must use split=='practice' only; build stratified sweep set + held-out group_ids for confirmation
import random
from collections import defaultdict
prac = [r for r in rows.values() if r['split']=='practice']
gids = sorted({r['group_id'] for r in prac}); random.seed(7); random.shuffle(gids)
held = set(gids[:len(gids)//3])
json.dump(sorted(held), open('heldout_gids.json','w'))
by = defaultdict(list)
for r in prac:
    if r['group_id'] not in held: by[(r['family'],r['view'])].append(r['id'])
keys = sorted(by); random.seed(3)
sw = []
while len(sw) < 128:
    for k in keys:
        if len(sw) < 128: sw.append(random.choice(by[k]))
json.dump(sw, open('sweep_ids.json','w'))
with open('notes.md','a') as f:
    f.write("- sweep_ids.json rebuilt: 128 practice-only (non-heldout) stratified; heldout_gids.json = 1/3 of practice group_ids, reserved for confirmation\n")
len(keys), len(held), Counter(rows[i]['family'] for i in sw)
```