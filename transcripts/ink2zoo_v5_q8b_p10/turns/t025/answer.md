```python
# Evaluate v2_random adapter (full LoRA) merged onto base, on the same 512 diag ids - pass 2
import json, os
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
base='$WSP_ROOT'
ts=adapter_tensors('v2_random')
edited=[]
for t in ts:
    w=load_original(t)
    d=adapter_delta('v2_random', t)
    w=w.float()+d.float()
    save_edit(t, w)
print('saved tensors', len(ts))
print(edited()[:5])
```