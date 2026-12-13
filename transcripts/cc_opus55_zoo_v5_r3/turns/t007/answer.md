```python
# Hypothesis: memory is limited; check it and compute norms streaming per adapter.
import gc, resource
F.clear(); gc.collect()
print(open('/proc/meminfo').read()[:300])
try: print(open('/sys/fs/cgroup/memory.max').read())
except Exception as e: print(e)
```