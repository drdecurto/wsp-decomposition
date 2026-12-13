```python
import json, math
rows = [json.loads(l) for l in open('gen_1.jsonl')]
from collections import Counter
print(Counter(r['failure'] for r in rows))
# look at a few wrong_answer examples with gold
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    prac[r['id']] = r
print(len(prac))
for r in rows[:3]:
    p = prac[r['id']]
    print('='*80)
    print('PROMPT USER:', p['prompt'][-1]['content'][:800])
    print('GOLD:', p['gold_response'])
```