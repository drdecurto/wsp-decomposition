```python
# Inspect answer pairs in detail
import json
from fractions import Fraction
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={json.loads(l)['id']: json.loads(l) for l in open(base)}
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl')]
shown=0
for r in rows:
    if r['failure']!='wrong_answer': continue
    g=json.loads(byid[r['id']]['gold_response']); 
    try: oj=json.loads(r['response'])
    except Exception: 
        print('PARSEFAIL', r['id']); continue
    ga=g['answer']; oa=oj.get('answer',{})
    print(r['id'], r['view'], r['language'], 'gold', ga, 'out', oa)
    shown+=1
    if shown>=15: break
```