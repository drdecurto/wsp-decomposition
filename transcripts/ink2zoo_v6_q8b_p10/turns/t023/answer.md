```python
import os, json
import torch, numpy as np
import safetensors.torch as st

ADAPTERS = ['v2_random','v2_random_s1','v2_random_s2','v2_mined','v2_mined_s1','v2_mined_s2',
            'v2_translated','v2_no_counterfactual','v3_random','v3_mined',
            'v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
# Let's check ADAPTERS and adapter_delta availability
try:
    print('ADAPTERS' , ADAPTERS[:3] if isinstance(ADAPTERS, list) else list(ADAPTERS))
except NameError:
    print('ADAPTERS not defined')
print('ZOO_INFO' , 'ZOO_INFO' in dir())
```