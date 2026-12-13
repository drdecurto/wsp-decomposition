```python
# Check memory availability and tensor sizes
import os, subprocess, gc, torch, json
def mem():
    with open('/proc/meminfo') as f:
        for l in f:
            if l.startswith(('MemAvailable','MemTotal','MemFree')):
                print(l.strip())
mem()
ts=adapter_tensors('v2_random')
print('n ts', len(ts))
for t in ts[:10]:
    B,A,scale=adapter_factors('v2_random',t)
    print(t, tuple(B.shape), tuple(A.shape), B.dtype, A.dtype)
```