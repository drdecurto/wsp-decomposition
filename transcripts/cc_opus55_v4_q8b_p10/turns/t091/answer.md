```python
# Check state: which fwd/gen outputs exist, and what notes say about tf7
import os, json
W='runs/cc_opus55_v4_q8b_p10/work'
print(sorted(os.listdir(W)))
for d in sorted(os.listdir(W)):
    if d.startswith('fwd_'):
        p=os.path.join(W,d,'meta.json')
        if os.path.exists(p):
            m=json.load(open(p)); print(d, {k:(v if len(str(v))<200 else str(v)[:200]) for k,v in m.items()})
print(edited())
```