```python
# Compare failing responses against gold to understand dominant failure modes.
import json
from collections import Counter
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
rows=[json.loads(l) for l in open(work+'/gen_1.jsonl')]
gen={r['id']:r for r in rows}
practice={}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    d=json.loads(l)
    if d['id'] in gen:
        practice[d['id']]=d
print(len(practice))
# look at a few wrong_answer cases
count=0
for rid,r in gen.items():
    if r['failure']=='wrong_answer' and count<3:
        d=practice[rid]
        print('='*80)
        print('GOLD', d['gold_response'][:300])
        print('RESP', r['response'][:300])
        count+=1
```