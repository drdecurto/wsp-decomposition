```python
# Create work dir, inspect zoo info and adapter list
import os, json
base='$WSP_ROOT'
work=base+'/runs/ink2zoo_v5_q8b_p10/work'
os.makedirs(work, exist_ok=True)
print(os.listdir(base+'/wsp/zoo8b'))
# find ZOO_INFO / ADAPTERS definitions - likely in kernel
print('ADAPTERS' in dir(), 'ZOO_INFO' in dir())
try:
    print(type(ADAPTERS), len(ADAPTERS))
    for a in ADAPTERS:
        print('---', a)
        print(ZOO_INFO[a].get('description') if isinstance(ZOO_INFO[a], dict) else ZOO_INFO[a])
except Exception as e:
    print('err', e)
```