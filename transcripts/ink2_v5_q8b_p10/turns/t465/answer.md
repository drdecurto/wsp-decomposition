```python
import json, collections
p='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
lines=[json.loads(l) for l in open(p+'gen_1.jsonl')]
fc=collections.Counter(l['failure'] for l in lines)
print(fc)
print('correct', sum(l['correct'] for l in lines))
```