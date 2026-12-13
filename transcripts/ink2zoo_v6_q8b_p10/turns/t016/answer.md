```python
import json, collections
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={r['id']: r for r in [json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]}
fails=[r for r in rows if not r['correct']]
print(collections.Counter(r['failure'] for r in fails))
for r in fails[:6]:
    g=gold[r['id']]
    print('----', r['id'], r['family'], r['view'], r['language'], 'expected', r['expected_status'])
    print('RESP:', r['response'][:400])
    print('GOLD:', g['gold_response'][:300])
```