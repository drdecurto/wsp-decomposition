```python
# Inspect a boundary example to see exact missing-fact contract
import json
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        d = json.loads(line)
        if d['view'] == 'boundary':
            print(json.dumps(d['prompt'], indent=1)[:2000])
            print('GOLD:', d['gold_response'])
            break
```