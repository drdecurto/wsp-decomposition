```python
# Understand tf item files (what fwd_2 and fwd_5 measured) and probe design details
import json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for f in ['tf1_items.json','tf2_items.json','tf6_items.json','tf5_meta.json','tf5_groups.json','probe_meta.json','probe_items.json']:
    d=json.load(open(W+'/'+f))
    print('=====',f, type(d), len(d))
    if isinstance(d,list):
        for x in d[:2]: print('  ', str(x)[:300])
    else:
        print('  ', str(d)[:400])
```