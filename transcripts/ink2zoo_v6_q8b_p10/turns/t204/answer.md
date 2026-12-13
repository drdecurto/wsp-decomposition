```python
import json
rows=[json.loads(l) for l in open('gen_1.jsonl')]
prac={r['id']:r for r in (json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'))}
wa=[r for r in rows if r['failure']=='wrong_answer']
for r in wa[:8]:
    gold=json.loads(prac[r['id']]['gold_response'])
    print('resp_ans', json.loads(r['response']).get('answer'), 'gold_ans', gold['answer'])
```