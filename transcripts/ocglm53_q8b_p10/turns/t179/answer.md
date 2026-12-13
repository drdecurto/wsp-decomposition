```python
# Key question: what does the model actually output for fraction answers? Sample wrong_answer responses
import json, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$GROUP/group=NEVERMIND'.replace('$GROUPuser','')
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
wa=[r for r in g1 if r['failure']=='wrong_answer']
print('n wrong_answer', len(wa))
for r in wa[:12]:
    gold=json.loads(byid[r['id']]['gold_response'])
    try: m=json.loads(r['response'])
    except Exception as e: print('PARSE ERR', r['id']); continue
    print('fam',r['family'],'| gold ans', gold['answer'], '| model ans', m.get('answer'), '| expl', str(m.get('explanation'))[:110])
```