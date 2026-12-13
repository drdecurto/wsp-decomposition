```python
# Load factors with clone() so mmaps are released; monitor VmSize
def vms(): return [l for l in open('/proc/self/status').read().split('\n') if l.startswith('VmSize')][0]
F={}
for a in ADAPTERS:
    for n in names:
        B_,A_,s=adapter_factors(a,n); F[(a,n)]=((B_.float()*s).clone(), A_.float().clone()); del B_,A_
    gc.collect()
    print(a, vms())
```