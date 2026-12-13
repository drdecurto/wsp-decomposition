```python
import numpy as np, torch
# reconstruct what v4_meannorms was: probably mean over the 3 v4c seeds of per-tensor delta norms
idx={n:i for i,n in enumerate(json.load(open('tensor_names.json')))}
order=np.argsort(-v4_meannorms)
for i in order[:20]:
    print(json.load(open('tensor_names.json'))[i], round(float(v4_meannorms[i]),4))
```