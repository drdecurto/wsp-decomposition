```python
import json, collections
rows=[json.loads(l) for l in open('gen_1.jsonl')]
prac={r['id']:r for r in (json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'))}
shown=0
for r in rows:
    if r['failure']=='wrong_facts':
        gold=json.loads(prac[r['id']]['gold_response']); resp=json.loads(r['response'])
        print(r['family'], r['view'], '| resp facts', resp.get('facts'), '| gold facts', gold['facts'])
        shown+=1
        if shown>=10: break
```