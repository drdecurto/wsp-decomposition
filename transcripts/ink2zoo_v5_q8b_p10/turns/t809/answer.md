```python
# Check /proc limits for this process (RLIMIT_AS may be small)
import resource, os
print('RLIMIT_AS', resource.getrlimit(resource.RLIMIT_AS))
print('RLIMIT_DATA', resource.getrlimit(resource.RLIMIT_DATA))
print('RLIMIT_FSIZE', resource.getrlimit(resource.RLIMIT_FSIZE))
print('RLIMIT_MEMLOCK', resource.getrlimit(resource.RLIMIT_MEMLOCK))
with open('/proc/self/status') as f:
    for line in f:
        if line.startswith(('VmSize','VmRSS','VmHWM','VmPeak')):
            print(line.strip())
```