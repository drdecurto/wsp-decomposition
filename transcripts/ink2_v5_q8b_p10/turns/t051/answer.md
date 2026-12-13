```python
# Break down failures by family, view
import json
from collections import Counter, defaultdict
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={json.loads(l)['id']: json.loads(l) for l in open(base)}
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl')]
agg=defaultdict(lambda: [0,0])
aggview=defaultdict(lambda: [0,0])
aggfail=defaultdict(lambda: Counter())
for r in rows:
    fam=r['family']; agg[fam][0]+= (r['failure'] is None); agg[fam][1]+=1
    aggview[r['view']][0]+= (r['failure'] is None); aggview[r['view']][1]+=1
    aggfail[fam][r['failure']]+=1
for fam,(c,n) in sorted(agg.items()):
    print(fam, f'{c}/{n}', dict(aggfail[fam]))
print()
for v,(c,n) in sorted(aggview.items()):
    print(v, f'{c}/{n}', c/n)
```