```python
import json
p='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
lines=[json.loads(l) for l in open(p+'gen_1.jsonl')]
for l in lines:
    if l['family']=='mean' and l['language']=='en':
        print(l['response'])
        break
```