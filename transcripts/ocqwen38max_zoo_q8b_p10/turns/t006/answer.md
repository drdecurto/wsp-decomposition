```python
import json, collections, sympy
from sympy.parsing.sympy_parser import parse_expr

path = "runs/ocqwen38max_zoo_q8b_p10/work/gen_1.jsonl"
recs = [json.loads(l) for l in open(path)]
print("records", len(recs), "keys", list(recs[0].keys()))
r0 = recs[0]
for k,v in r0.items():
    s = str(v)
    print(k, ":", s[:200])
```