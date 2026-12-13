```python
# Read key meta/summary files to reconstruct findings
import os, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for f in ['notes.md','probe_meta.json','pv_meta.json','pv2_meta.json','pv2b_meta.json','fwd_2/meta.json','fwd_5/meta.json','fwd_6/meta.json','heldout_groups.json','tf5_groups.json','gen1_responses.json']:
    p=os.path.join(W,f)
    if os.path.exists(p):
        print('='*20, f)
        s=open(p).read()
        print(s[:2500])
```