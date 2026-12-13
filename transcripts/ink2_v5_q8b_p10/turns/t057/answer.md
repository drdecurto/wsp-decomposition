```python
# Inspect wrong_facts 'other' examples
import json
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={json.loads(l)['id']: json.loads(l) for l in open(base)}
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl')]
shown=0
for r in rows:
    if r['failure']!='wrong_facts': continue
    b=byid[r['id']]
    try:
        oj=json.loads(r['response']); gj=json.loads(b['gold_response'])
    except Exception:
        continue
    ofats=oj.get('facts',{}); gfacts=gj['facts']
    if any(isinstance(v,str) and '=' in v for k,v in ofats.items() if k in gfacts): continue
    if ofats.get('efficiency') in ('0.8','0.80','0.800'): continue
    print('id',r['id'],r['view'],r['language'],'fam',r['family'])
    print('GOLD facts', gfacts)
    print('OUT  facts', ofats)
    print('====')
    shown+=1
    if shown>=12: break
```