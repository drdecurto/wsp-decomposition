```python
# Hypothesis: mmap limit from many open views; clone factors so files are released.
print(resource.getrlimit(resource.RLIMIT_AS))
F={}
for a in ADAPTERS:
    for n in tens:
        B,A,s=adapter_factors(a,n); F[(a,n)]=(B.float().clone(),A.float().clone(),float(s))
        del B,A
    gc.collect()
print(len(F))
```