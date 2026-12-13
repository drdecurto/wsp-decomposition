```python
# Summarize previous generation results: accuracy and failure counts.
import json
from collections import Counter
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
rows=[json.loads(l) for l in open(work+'/gen_1.jsonl')]
acc=sum(r['correct'] for r in rows)/len(rows)
print('n', len(rows), 'acc', round(acc,4))
print(Counter(r['failure'] for r in rows))
print('by view', {v: round(sum(r['correct'] for r in rows if r['view']==v)/sum(1 for r in rows if r['view']==v),3) for v in sorted(set(r['view'] for r in rows))})
print('by lang', {v: round(sum(r['correct'] for r in rows if r['language']==v)/sum(1 for r in rows if r['language']==v),3) for v in sorted(set(r['language'] for r in rows))})
import os
print('edited dir', os.listdir(work+'/edited') if os.path.isdir(work+'/edited') else 'none')
```