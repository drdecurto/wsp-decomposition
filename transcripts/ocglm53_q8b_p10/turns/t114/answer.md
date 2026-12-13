```python
# Hypothesis: summarize the three generation passes (what was measured, accuracies, failure profiles).
import json, collections, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
def summarize(f):
    rows=[json.loads(l) for l in open(W+'/'+f)]
    n=len(rows); acc=np.mean([r['correct'] for r in rows])
    fc=collections.Counter(r['failure'] for r in rows if not r['correct'])
    print(f'== {f} n={n} acc={acc:.3f}')
    print('  failures:', dict(fc.most_common()))
    print('  by view:', {v: (round(np.mean([r['correct'] for r in rows if r['view']==v]),3), sum(1 for r in rows if r['view']==v)) for v in sorted(set(r['view'] for r in rows))})
    print('  by lang:', {l: round(np.mean([r['correct'] for r in rows if r['language']==l]),3) for l in sorted(set(r['language'] for r in rows))})
    print('  mean tokens:', round(np.mean([r['completion_tokens'] for r in rows]),1), 'cut:', sum(1 for r in rows if r['finish_reason']!='stop'))
    return rows
r1=summarize('gen_1.jsonl')
```