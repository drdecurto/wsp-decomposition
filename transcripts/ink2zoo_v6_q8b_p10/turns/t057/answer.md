```python
# Rank individual tensors by consensus norm to pick an 8-tensor edit
import numpy as np, json
names = json.load(open('tensor_names.json'))
sum_norms = np.load('consensus_sumnorms.npy')
mean_norms = np.load('consensus_meannorms.npy')
order = np.argsort(-sum_norms)
for i in order[:16]:
    print(names[i], 'sum', round(sum_norms[i],2), 'mean', round(mean_norms[i],2))
```