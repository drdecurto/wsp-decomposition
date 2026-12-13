```python
# Hypothesis: the practice file uses different split/view labels than expected; inspect schema and select the correct unseen group set without wasting a forward pass.
from collections import Counter
print('rows',len(rows),'keys',rows[0].keys())
for k in ['split','view','language','family','expected_status']:
 print(k,Counter(str(r.get(k)) for r in rows).most_common(20))
print('sample', {k:rows[0].get(k) for k in rows[0] if k not in ['prompt','item']})
print('group counts',len(set(r['group_id'] for r in rows)))
```