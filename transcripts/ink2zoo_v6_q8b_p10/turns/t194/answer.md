```python
import numpy as np, json
v4_meannorms=np.load('v4_meannorms.npy'); v4_sumnorms=np.load('v4_sumnorms.npy')
consensus_meannorms=np.load('consensus_meannorms.npy'); consensus_sumnorms=np.load('consensus_sumnorms.npy')
names=json.load(open('tensor_names.json'))
order=np.argsort(-v4_meannorms)
for i in order[:20]:
    print(names[i], 'v4m', round(float(v4_meannorms[i]),4), 'cons', round(float(consensus_meannorms[i]),4))
```