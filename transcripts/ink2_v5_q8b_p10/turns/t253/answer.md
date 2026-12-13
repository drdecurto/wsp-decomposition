```python
import json
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    prac[r['id']] = r
rows = [json.loads(l) for l in open('gen_1.jsonl')]
wa = [r for r in rows if r['failure']=='wrong_answer']
# compare gold answer vs model answer
import re
def parse_ans(s):
    try:
        d = json.loads(s)
        return d.get('answer', {})
    except Exception:
        return None
n=0
for r in wa[:15]:
    p = prac[r['id']]
    g = json.loads(p['gold_response'])
    m = parse_ans(r['response'])
    print(p['family'], p['view'], '| gold', g['answer'], '| model', m)
```