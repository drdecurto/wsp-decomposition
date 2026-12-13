```python
import os, json, glob
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
print(os.listdir(work+'/edited'))
print('---diag_ids---')
print(open(work+'/diag_ids.json').read()[:2000])
print('---adapter_norm2 head---')
print(open(work+'/adapter_norm2.json').read()[:1500])
```