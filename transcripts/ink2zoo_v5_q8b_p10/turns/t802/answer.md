```python
# Free memory and process per-adapter to disk-backed npz instead of keeping all in RAM
import gc, os
gc.collect()
print('ok')
```