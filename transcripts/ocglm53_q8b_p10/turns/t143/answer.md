```python
import json, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for f in ['pv_meta.json','pv2_meta.json','pv2b_meta.json','probe_meta.json','tf5_meta.json','fwd_2/meta.json','fwd_5/meta.json','tf5_groups.json']:
    try:
        d=json.load(open(W+'/'+f))
        s=json.dumps(d)
        print('=====',f, s[:600])
    except Exception as e:
        print(f,'ERR',e)
```

STRUCTURED_RECONSTRUCTION_PASS