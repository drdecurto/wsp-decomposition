```python
# Read the system message contract and count wrong_facts categories precisely
import json, collections
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
rows = [json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
d = rows[0]
for m in d['prompt']:
    print(m['role'].upper(), ':', m['content'][:1500])
    print('---')
```