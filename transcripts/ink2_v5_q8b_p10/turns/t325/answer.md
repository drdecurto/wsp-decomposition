```python
import json
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); gold[r['id']]=r
# boundary examples with model status
shown=0
for r in rows:
    if r['view']=='boundary' and shown<12:
        g=gold[r['id']]; gr=json.loads(g['gold_response']); resp=json.loads(r['response']) if r['response'].strip().startswith('{') else {}
        print('---', r['id'], r['family'], r['expected_status'], '->', resp.get('status'), '| model ans', json.dumps(resp.get('answer'))[:80])
        shown+=1
```