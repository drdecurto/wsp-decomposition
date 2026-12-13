```python
import json
from collections import Counter
rows = [json.loads(l) for l in open('gen_1.jsonl')]
gold = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    gold[r['id']] = r

def parse_resp(resp):
    try:
        return json.loads(resp)
    except Exception:
        return None

# classify wrong_answer: facts match gold? answer parse?
n_facts_ok = 0; n_facts_bad = 0; n_noparse = 0
for r in rows:
    if r['failure'] == 'wrong_answer':
        p = parse_resp(r['response'])
        g = json.loads(gold[r['id']]['gold_response'])
        if p is None:
            n_noparse += 1; continue
        if p.get('facts') == g.get('facts'):
            n_facts_ok += 1
        else:
            n_facts_bad += 1
print('wrong_answer: facts_ok', n_facts_ok, 'facts_bad', n_facts_bad, 'noparse', n_noparse)
```