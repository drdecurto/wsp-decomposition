```python
# Reconstruct: original prompt wording (system+user), key-order mentions, and full taxonomy
import json, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
BYID={r['id']:r for r in P}
print('rows',len(P))
# 1) full prompt of one base row and one boundary row
for want in [('en','base'),('en','boundary'),('es','boundary')]:
    for r in P:
        if r['language']==want[0] and r['view']==want[1]:
            print('='*30, want, r['family'])
            for m in r['prompt']:
                print('---',m['role'],'---'); print(m['content'][:700])
            print('WORLD:', json.dumps(r['world'])[:300])
            print('GOLD:', json.dumps(r['gold_response'])[:400])
            break
# 2) does any prompt mention key order?
cnt=0
for r in P[:3000]:
    u=r['prompt'][-1]['content']
    if 'order' in u.lower(): cnt+=1
print('prompts mentioning order (first 3000):',cnt)
```
...