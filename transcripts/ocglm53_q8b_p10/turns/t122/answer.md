```python
# Hypothesis: fwd_2's 794 texts are probe texts; meta has items/tags. Inspect its meta keys fully.
import json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
m=json.load(open(W+'/fwd_2/meta.json'))
print(m.keys())
for k,v in m.items():
    if k=='n_tokens': continue
    print('==',k, len(v) if isinstance(v,(list,dict)) else v)
    print(json.dumps(v[:6] if isinstance(v,list) else v)[:600])
```