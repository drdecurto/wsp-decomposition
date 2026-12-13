```python
# Hypothesis: PRACTICE got clobbered; reload practice data fresh into clean variables.
import json, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
PR=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
print(len(PR), sorted(PR[0].keys()))
print({k:(str(v)[:120]) for k,v in PR[0].items() if k!='prompt'})
PM={r['id']:r for r in PR}
rows=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
wa=[r for r in rows if r['failure']=='wrong_answer']
print('n wrong_answer', len(wa))
import re
for r in wa[:8]:
    ga=json.loads(PM[r['id']]['gold_response'])
    try: ma=json.loads(r['response'])
    except Exception: ma={}
    print('---', r['family'], r['view'], r['language'], 'status', ga['status'])
    print(' gold ans:', str(ga.get('answer'))[:150])
    print(' model ans:', str(ma.get('answer'))[:150])
```