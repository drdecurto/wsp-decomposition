```python
# Look at record structure and failures
import json
path='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl'
rows=[json.loads(l) for l in open(path)]
from collections import Counter
print(Counter(r['failure'] for r in rows))
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={}
for line in open(base):
    r=json.loads(line); byid[r['id']]=r
shown=0
for r in rows:
    if r['failure']=='wrong_answer' and shown<4:
        b=byid[r['id']]
        print('id',r['id'],'view',r['view'],'lang',r['language'],'fam',r['family'])
        print('WORLD:', json.dumps(b['world'], ensure_ascii=False)[:200])
        print('GOLD:', b['gold_response'][:300])
        print('OUT:', r['response'][:400])
        print('====')
        shown+=1
```