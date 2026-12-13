```python
# Compare wrong answers vs gold more carefully: check fraction-format issue and instruction adherence
import json
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={json.loads(l)['id']: json.loads(l) for l in open(base)}
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl')]
# For energy family: look at output patterns
for fam in ['energy']:
    shown=0
    for r in rows:
        if r['family']==fam and shown<6:
            g=byid[r['id']]['gold_response']
            print('id',r['id'],'fail',r['failure'])
            print('GOLD',g[:200])
            print('OUT',r['response'][:400].replace('\n',' '))
            print('====')
            shown+=1
```