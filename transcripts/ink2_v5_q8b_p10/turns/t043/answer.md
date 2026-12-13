```python
# Analyze failure details from gen_1.jsonl
import json
path='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl'
rows=[json.loads(l) for l in open(path)]
print(len(rows), rows[0].keys())
from collections import Counter
print(Counter(r.get('grade',{}).get('failure') for r in rows))
# show a few wrong_answer examples
shown=0
for r in rows:
    g=r.get('grade',{})
    if g.get('failure')=='wrong_answer' and shown<5:
        print('id',r['id'],'view',r.get('view'),'lang',r.get('language'))
        print('GOLD:', r.get('gold_response','')[:300])
        print('OUT:', r.get('output','')[:400])
        print('====')
        shown+=1
```