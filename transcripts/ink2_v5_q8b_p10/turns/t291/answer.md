```python
import json
from collections import Counter
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
cnt=Counter()
for line in open(prac):
    r=json.loads(line)
    if r['family']!='energy': continue
    u=r['prompt'][1]['content']
    if r['view']=='units':
        if cnt['units']<2:
            print("="*100)
            print(u[:2000])
            print("GOLD", r['gold_response'][:400])
        cnt['units']+=1
print("units energy rows:", cnt['units'])
```