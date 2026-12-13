```python
# Check memory; retry factor loading with clones and gc
import gc, resource, subprocess
print(subprocess.run(['free','-g'],capture_output=True,text=True).stdout)
F={}; gc.collect()
B,A_,s=adapter_factors(ADAPTERS[0],names[0]); print(B.shape,A_.shape,s,B.dtype)
```