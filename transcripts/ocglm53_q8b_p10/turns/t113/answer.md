```python
# Hypothesis: gen_3/gen_4 are "both" passes from prior session; summarize each gen file to reconstruct findings.
import json, os, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for f in ['gen_1.jsonl','gen_3.jsonl','gen_4.jsonl']:
    rows=[json.loads(l) for l in open(W+'/'+f)]
    print('==',f,'n=',len(rows))
    print('keys:', sorted(rows[0].keys()))
    # find grade-ish keys
    for k in rows[0].keys():
        if any(s in k for s in ('grade','ok','correct','fail','model','acc')):
            print(' ', k, rows[0][k] if not isinstance(rows[0][k],(dict,list)) else str(rows[0][k])[:200])
    break
```