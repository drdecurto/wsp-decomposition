```python
import json
base='$WSP_ROOT/wsp/practice_v2'
rows=[]
with open(base+'/practice.jsonl') as f:
    for i,line in enumerate(f):
        rows.append(json.loads(line))
        if i>=5: break
for r in rows[:3]:
    print(json.dumps({k:(v if k!='prompt' else v) for k,v in r.items()}, indent=1)[:4000])
    print('='*80)
```