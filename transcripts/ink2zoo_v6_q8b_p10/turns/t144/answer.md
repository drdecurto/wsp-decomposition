```python
import json, collections
rows = [json.loads(l) for l in open('gen_1.jsonl')]
wf = [r for r in rows if r.get('failure')=='wrong_facts']
ws = [r for r in rows if r.get('failure')=='wrong_status']
print('wrong_facts examples')
for r in wf[:5]:
    g = json.loads(pract[r['id']]['gold_response'])
    m = json.loads(r['response'])
    print('id', r['id'], 'view', r['view'], 'lang', r['language'])
    print(' gold facts', g.get('facts'))
    print(' model facts', m.get('facts'))
    print()
print('wrong_status examples')
for r in ws[:5]:
    g = json.loads(pract[r['id']]['gold_response'])
    m = json.loads(r['response'])
    print('id', r['id'], 'view', r['view'], 'gold status', g.get('status'), 'model', m.get('status'))
```