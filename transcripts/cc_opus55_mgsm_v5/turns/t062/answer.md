```python
# List work folder to find pass-6 outputs
import os
W='runs/cc_opus55_mgsm_v5/work'
print(os.getcwd()); print(sorted(os.listdir(W)) if os.path.exists(W) else 'no W')
```