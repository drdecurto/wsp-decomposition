```python
import json
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
with open(prac) as f:
    for l in f:
        r = json.loads(l)
        if r['id'] == '3d30d8d72a1f23ac14ad0858':
            print(json.dumps(r['prompt'], indent=2, ensure_ascii=False)[:4000])
            print("GOLD", r['gold_response'])
            break
```