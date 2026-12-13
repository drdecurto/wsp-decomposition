```python
import json, os
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
with open(os.path.join(W,"gen_2_s1.jsonl")) as f:
    d=json.loads(f.readline())
print(type(d), list(d.keys()) if isinstance(d,dict) else None)
print(json.dumps(d, indent=1)[:1500])
```