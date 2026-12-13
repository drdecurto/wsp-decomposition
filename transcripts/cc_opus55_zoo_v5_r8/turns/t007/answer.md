```python
# Memory info via /proc; loaded so far
print(open('/proc/meminfo').read()[:300]); print(resource.getrlimit(resource.RLIMIT_AS)); print(len(F))
```