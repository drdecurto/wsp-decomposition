```python
import json
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l); prac[r['id']] = r
rows = [json.loads(l) for l in open('gen_1.jsonl')]
for fail in ['wrong_status', 'invalid_json', 'cut_at_max_tokens']:
    print('#'*80)
    print(fail)
    for r in rows:
        if r['failure'] != fail: continue
        p = prac[r['id']]
        g = json.loads(p['gold_response'])
        try:
            m = json.loads(r['response'])
            mstat = m.get('status')
        except Exception:
            m = None; mstat = '<unparseable>'
        print(p['family'], p['view'], p['language'], '| gold', g['status'], '| model', mstat)
```