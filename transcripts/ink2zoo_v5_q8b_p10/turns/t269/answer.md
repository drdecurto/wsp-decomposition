```python
# Check the actual memory limit for this process
import resource
cur = resource.getrlimit(resource.RLIMIT_AS)
print(cur)
print(cur[0]/1e9 if cur[0]>0 else "inf", "GB")
```