```python
import json
p='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
lines=[json.loads(l) for l in open(p+'gen_1.jsonl')]
print(len(lines), list(lines[0].keys()))
```