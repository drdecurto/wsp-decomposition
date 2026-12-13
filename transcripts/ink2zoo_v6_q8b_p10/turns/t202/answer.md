```python
import json
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
print('rows', len(rows))
by_id={r['id']:r for r in rows}
for rid in ['7dd3cb0d2cd32a5f7beadf54']:
    r=by_id[rid]
    print('gold:', r['gold_response'])
    print('world:', r['world'])
```