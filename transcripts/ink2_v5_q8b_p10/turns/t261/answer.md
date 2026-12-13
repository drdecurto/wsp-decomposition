```python
import json
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l); prac[r['id']] = r
rows = [json.loads(l) for l in open('gen_1.jsonl')]
wf = [r for r in rows if r['failure']=='wrong_facts']
# check answer correctness among wrong_facts
ans_ok = 0
for r in wf:
    p = prac[r['id']]
    g = json.loads(p['gold_response'])
    try:
        m = json.loads(r['response'])
    except Exception:
        continue
    ans_ok += (m.get('answer') == g['answer'])
print('wrong_facts with exact-answer match:', ans_ok, '/', len(wf))
# boundary examples with numeric facts
for r in wf:
    p = prac[r['id']]
    if p['view']=='boundary' and p['family']=='variance':
        print('MODEL:', r['response'][:600])
        print('GOLD:', p['gold_response'][:300])
        break
```