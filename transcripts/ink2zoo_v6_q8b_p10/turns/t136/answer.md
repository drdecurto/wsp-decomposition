```python
import numpy as np, json
tn = json.load(open('tensor_names.json'))
for arr in ['v4_meannorms.npy','consensus_meannorms.npy']:
    a = np.load(arr)
    idx = np.argsort(-a)[:15]
    print('==', arr)
    for i in idx:
        print(tn[i], round(float(a[i]),6))
```