```python
import os, json
print(os.listdir('$WSP_ROOT/wsp/../..') if False else '')
base='$WSP_ROOT/wsp/ink2zoo_v6_q8b_p10/work'
# work dir is runs/... relative? try both
for p in ['runs/ink2zoo_v6_q8b_p10/work','$WSP_ROOT/wsp/ink2zoo_v6_q8b_p10/work']:
    if os.path.isdir(p):
        print('DIR', p, os.listdir(p))
```