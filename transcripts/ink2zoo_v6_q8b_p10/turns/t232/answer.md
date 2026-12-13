```python
# Understand tensor_stats layout and how consensus was computed
import numpy as np, json
ts = np.load('tensor_stats.npy')
print(ts.shape)
print(ts[:3])
tn = json.load(open('tensor_names.json'))
```