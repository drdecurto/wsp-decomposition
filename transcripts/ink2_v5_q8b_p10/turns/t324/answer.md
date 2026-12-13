```python
import json
from collections import Counter
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); gold[r['id']]=r
# Correct answer formats
print('=== correct answer formats')
for r in rows:
    if r['failure'] is not None: continue
    resp=json.loads(r['response'])
    print(' ', r['family'], r['view'], json.dumps(resp.get('answer')), '| status', resp.get('status'))
```