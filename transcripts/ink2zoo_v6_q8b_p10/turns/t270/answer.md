```python
import resource, os
for what in [resource.RLIMIT_AS, resource.RLIMIT_DATA, resource.RLIMIT_STACK, resource.RLIMIT_MEMLOCK]:
    print(resource.getrlimit(what))
print("torch threads", torch.get_num_threads())
```