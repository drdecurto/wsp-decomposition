```python
import json, collections
rows=[json.loads(l) for l in open('gen_1.jsonl')]
prac={r['id']:r for r in (json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'))}
for r in rows:
    if r['failure'] in ('wrong_facts','wrong_status'):
        gold=json.loads(prac[r['id']]['gold_response']); resp=json.loads(r['response'])
        print(r['failure'], r['family'], r['view'], '| resp_st', resp.get('status'), 'gold_st', gold['status'])
        shown=shown+1 if 'shown' in dir() else 1
        if shown>=12: break
```