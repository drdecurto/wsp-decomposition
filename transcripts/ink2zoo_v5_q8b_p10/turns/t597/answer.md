```python
import json
p='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
with open(p) as f:
    for i,l in enumerate(f):
        r=json.loads(l)
        if r.get('split')!='practice': continue
        print(r['family'], r['language'], r['view'])
        print(json.dumps(r['gold_response'])[:800])
        break
```