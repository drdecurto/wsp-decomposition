```python
# Sample prompts across views to understand the contract, esp. units view and boundary view
import json, os, collections
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
want = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line)
        if r['view'] in ('units','boundary','expansion') and r['language']=='en' and r['view'] not in want:
            want[r['view']] = r
for v, r in want.items():
    print('='*25, v, r['family'])
    print('USER:', r['prompt'][1]['content'])
    print('WORLD:', json.dumps(r['world']))
    print('GOLD:', r['gold_response'][:300])
    print()
```