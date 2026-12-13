

Now I see it: **every** group in both splits was already touched by my earlier passes (240 measured groups = all 240 groups). So there are no fully-unseen group_ids. But my edit was *derived from the zoo's robustness ranking* (not tuned row-by-row on these), so the practice rows serve to validate, not to fit. The key decision-relevant measurement I'm missing is a clean **paired original-vs-edited** comparison on a test-mirroring sample. Let me lock in the clean sample and run the decisive **both** pass.

```python
# Finalize clean sample A (512, 8 test views, balanced families/langs); verify ids file is a plain list
import json, os
from collections import Counter
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
aids=json.load(open(WORK+"/cleanA_ids.json"))
bids=json.load(open(WORK+"/cleanB_ids.json"))
print("cleanA ids:", len(aids), "type list of:", type(aids[0]).__name__, "sample:", aids[0])
print("cleanB ids:", len(bids))
# confirm they are valid practice/transfer rows
PRACTICE = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
rows={json.loads(l)['id']: json.loads(l) for l in open(PRACTICE)}
print("A all in rows:", all(i in rows for i in aids), " A split:", Counter(rows[i]['split'] for i in aids))
print("A views:", Counter(rows[i]['view'] for i in aids))
print("A families:", Counter(rows[i]['family'] for i in aids))
print("B split:", Counter(rows[i]['split'] for i in bids), " B families:", Counter(rows[i]['family'] for i in bids))
```