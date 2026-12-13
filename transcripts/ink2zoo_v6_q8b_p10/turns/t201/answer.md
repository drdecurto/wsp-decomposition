```python
import json, collections
rows=[json.loads(l) for l in open('gen_1.jsonl')]
fail=[r for r in rows if not r['correct']]
print('n', len(rows), 'fail', len(fail))
for r in fail[:3]:
    print('='*80)
    print('id', r['id'], 'family', r['family'], 'lang', r['language'], 'view', r['view'], 'failure', r['failure'])
    print('RESP', r['response'][:400])
```