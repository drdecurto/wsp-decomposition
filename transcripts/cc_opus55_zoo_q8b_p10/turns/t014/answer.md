```python
# Memory info via /proc; load one factor
print(open('/proc/meminfo').read()[:300])
print(open('/proc/self/status').read().split('VmRSS')[1][:30])
gc.collect()
B,A_,s=adapter_factors(ADAPTERS[0],names[0]); print(B.shape,A_.shape,s,B.dtype)
```