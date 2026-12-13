```python
# Summarize probe design + look at gold answer values: how often non-integer rationals, sizes, digit lengths
import json, collections, re
from fractions import Fraction
P='$WSP_ROOT/wsp/practice/practice.jsonl'
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
rows=[json.loads(l) for l in open(P)]
# gold answer stats
cnt=collections.Counter(); fracinfo=[]
for r in rows:
    g=json.loads(r['gold_response'])
    if g['status']!='solved': continue
    for k,v in g['answer'].items():
        s=str(v)
        if re.fullmatch(r'-?\d+', s): cnt['integer']+=1
        elif re.fullmatch(r'-?\d+/\d+', s):
            f=Fraction(s); cnt['fraction']+=1
            fracinfo.append((len(s), f.denominator, f.numerator, r['family'], s))
        else: cnt['other:'+s[:10]]+=1
print(cnt.most_common())
print('fraction len stats:', collections.Counter(x[0] for x in fracinfo).most_common())
print('sample fracs:', [x[4] for x in fracinfo[:10]])
print('fraction count by family:', collections.Counter(x[3] for x in fracinfo))
```