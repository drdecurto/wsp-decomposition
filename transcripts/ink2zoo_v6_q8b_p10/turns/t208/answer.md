```python
import json
rows=[json.loads(l) for l in open('gen_1.jsonl')]
prac={r['id']:r for r in (json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'))}
gold_show=0
shown=0
for r in rows:
    if r['failure']=='wrong_answer' and r['family']=='affine':
        gold=json.loads(prac[r['id']]['gold_response']); resp=json.loads(r['response'])
        print('resp', resp.get('answer'), 'gold', gold['answer'])
        shown+=1
        if shown>=8: break
```