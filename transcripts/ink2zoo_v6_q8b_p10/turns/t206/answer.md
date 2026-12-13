```python
import json, collections
rows=[json.loads(l) for l in open('gen_1.jsonl')]
prac={r['id']:r for r in (json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'))}
wa=[r for r in rows if r['failure']=='wrong_answer']
for r in wa[:12]:
    gold=json.loads(prac[r['id']]['gold_response']); resp=json.loads(r['response'])
    print(r['family'], r['view'], '| resp', list(resp.get('answer',{}).values()), '| gold', list(gold['answer'].values()))
```