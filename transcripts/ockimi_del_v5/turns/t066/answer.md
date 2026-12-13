```python
# Inspect the exact prior attribution method and tensor layouts; avoid repeating the orientation/pooling mistakes.
import os, json, numpy as np
for i in range(31,46):
    p=f'.kq/code_{i}.py'
    if os.path.exists(p):
        s=open(p).read()
        print('\n### CODE',i,'\n',s[:8500])
        o=f'.kq/out_{i}.json'
        if os.path.exists(o): print('OUT',open(o).read()[:1000])
for d in ['fwd_2','fwd_5','fwd_6']:
    print('\n',d,open(d+'/meta.json').read()[:3000])
    for f in ['token_logprobs.npy','topk_ids.npy','mlp_act_L35.npy','hidden_L36.npy']:
        p=d+'/'+f
        if os.path.exists(p):
            x=np.load(p,mmap_mode='r'); print(f,x.shape,x.dtype)
```