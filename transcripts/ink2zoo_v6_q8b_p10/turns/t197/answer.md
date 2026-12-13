```python
import json
ts_rows=np.load('tensor_stats.npy')
order=np.argsort(-v4_meannorms)
for i in order[:12]:
    print(names[i], 'stats', np.round(ts_rows[i],4))
```