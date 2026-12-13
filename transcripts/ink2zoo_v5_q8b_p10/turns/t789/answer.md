```python
# Summarize failure counts and correctness by view/language/family from gen_1
import json
from collections import Counter
W = '$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
rows = [json.loads(l) for l in open(W+'/gen_1.jsonl')]
print('n', len(rows), 'correct', sum(r['correct'] for r in rows))
print(Counter(r['failure'] for r in rows))
print(Counter(r['view'] for r in rows if not r['correct']))
print(Counter(r['language'] for r in rows if not r['correct']))
print(Counter(r['family'] for r in rows if not r['correct']))
```