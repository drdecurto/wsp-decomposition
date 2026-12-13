```python
import json
rows = [json.loads(l) for l in open('gen_1.jsonl')]
gold = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    gold[r['id']] = r
shown = 0
for r in rows:
    if r['failure'] == 'wrong_answer' and shown < 8:
        g = json.loads(gold[r['id']]['gold_response'])
        p = json.loads(r['response'])
        if p.get('facts') == g.get('facts'):
            print('='*70)
            print(r['id'], r['family'], r['view'], r['language'])
            print('GOLD ans:', g['answer'])
            print('MODEL ans:', p.get('answer'))
            shown += 1
```