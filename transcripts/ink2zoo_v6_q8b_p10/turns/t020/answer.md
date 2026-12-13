```python
import json, collections
rows=[json.loads(l) for l in open('gen_1.jsonl')]
fails=[r for r in rows if not r['correct']]
wf=[r for r in fails if r['failure']=='wrong_facts']
ws=[r for r in fails if r['failure']=='wrong_status']
for r in wf[:6]:
    print('FACTS', r['family'], r['view'], r['language'])
    print(' RESP', r['response'][:250].replace('\n',' '))
for r in ws[:8]:
    print('STATUS', r['family'], r['view'], r['language'], 'expected', r['expected_status'])
    print(' RESP', r['response'][:200].replace('\n',' '))
```