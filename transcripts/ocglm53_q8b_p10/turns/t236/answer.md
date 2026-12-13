```python
# Understand prompts/gold format, quantify failure subtypes, recover variant effects from gen_3/gen_4
import json, os, re, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
r0=g1[0]; pr=prac[r0['id']]
print('PROMPT STRUCTURE:', type(pr['prompt']), [m['role'] for m in pr['prompt']] if isinstance(pr['prompt'],list) else 'str')
print('--- SYSTEM:'); print(pr['prompt'][0]['content'][:900])
print('--- USER (first 700):'); print(pr['prompt'][1]['content'][:700])
print('--- GOLD:', pr['gold_response'][:300])
```