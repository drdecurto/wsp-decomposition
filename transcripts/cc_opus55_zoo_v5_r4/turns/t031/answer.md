Saving Edit #2 to notes, then preparing a 128-problem file for a strength sweep. The sweep tests whether the consensus delta shows a dose-response at amplified strengths.

```python
# hypothesis: consensus delta on 8 tensors is too small at a=1 (0.4% rel); a sweep at a=1,2,4 will show whether it carries a real effect
import json, random, shutil, os
ids = json.load(open('probe_ids.json'))
rows = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line); rows[r['id']] = r
random.seed(1)
sw = random.sample(ids, 128)
json.dump(sw, open('sweep_ids.json','w'))
os.makedirs('best_2', exist_ok=True)
for fn in os.listdir('edited'):
    shutil.copy(os.path.join('edited', fn), 'best_2')
with open('notes.md','a') as f:
    f.write("\n- run 23: EDIT#2 saved (consensus top-8, rel ~0.40-0.44%, sign-agreement 0.55-0.65); copied to best_2/\n- plan: PASS2 sweep a in {1,2,4} on sweep_ids.json (128 of probe_ids)\n")
from collections import Counter
Counter((rows[i]['family'], rows[i]['view']) for i in sw).most_common(3), len(sw)
```