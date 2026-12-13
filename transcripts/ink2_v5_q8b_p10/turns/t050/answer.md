```python
# Inspect wrong_facts and wrong_status cases
import json
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={json.loads(l)['id']: json.loads(l) for l in open(base)}
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl')]
for fail in ['wrong_facts','wrong_status','invalid_json','cut_at_max_tokens']:
    print('######', fail)
    shown=0
    for r in rows:
        if r['failure']!=fail: continue
        b=byid[r['id']]
        print('id',r['id'],r['view'],r['language'],'fam',r['family'])
        print('GOLD:', b['gold_response'][:250])
        print('OUT:', r['response'][:300].replace('\n',' '))
        print('---')
        shown+=1
        if shown>=4: break
```