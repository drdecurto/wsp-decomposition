```python
import json
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
for f in ["sample_ids.json","sweep_ids.json","sample_A.json","sample_C.json"]:
    d=json.load(open(os.path.join(W,f)))
    s=json.dumps(d)
    print(f, s[:800])
    print("---")
```