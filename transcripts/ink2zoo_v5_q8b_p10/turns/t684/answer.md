```python
# Check process limits that might block mmap
import resource
print(resource.getrlimit(resource.RLIMIT_AS))
print(resource.getrlimit(resource.RLIMIT_NOFILE))
print(resource.getrlimit(resource.RLIMIT_MEMLOCK))
```