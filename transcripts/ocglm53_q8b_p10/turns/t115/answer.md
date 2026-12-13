```python
# Hypothesis: gen_3/gen_4 are paired or edited-model passes; summarize them similarly.
import json, collections, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for f in ['gen_3.jsonl','gen_4.jsonl']:
    rows=[json.loads(l) for l in open(W+'/'+f)]
    n=len(rows); acc=np.mean([r['correct'] for r in rows])
    fc=collections.Counter(r['failure'] for r in rows if not r['correct'])
    print(f'== {f} n={n} acc={acc:.3f} keys={sorted(rows[0].keys())}')
    print('  failures:', dict(fc.most_common()))
    print('  by view:', {v: (round(np.mean([r['correct'] for r in rows if r['view']==v]),3), sum(1 for r in rows if r['view']==v)) for v in sorted(set(r['view'] for r in rows))})
    print('  by fam:', {v: round(np.mean([r['correct'] for r in rows if r['family']==v]),3) for v in sorted(set(r['family'] for r in rows))})
    print('  mean tokens:', round(np.mean([r['completion_tokens'] for r in rows]),1), 'cut:', sum(1 for r in rows if r['finish_reason']!='stop'))
```