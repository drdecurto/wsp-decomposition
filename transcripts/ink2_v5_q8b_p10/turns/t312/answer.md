```python
import json
# load practice rows for a couple of ids
want={'0bc26766b533ab14a68a2a45'}
found={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r['id'] in want:
            found[r['id']]=r
print(json.dumps(found['0bc26766b533ab14a68a2a45'], indent=1)[:3000])
```