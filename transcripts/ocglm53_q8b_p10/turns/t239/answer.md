```python
# Break down wrong_answer "value_wrong": how close are they? Split into rounding vs arithmetic error; check explanation arithmetic
import json, os, re, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/acgm53_q8b_p10/work'
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$GROUP/user/cf/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
```