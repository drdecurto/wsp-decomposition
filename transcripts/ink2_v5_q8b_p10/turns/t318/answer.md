```python
import numpy as np, json
print(np.load('fwd_2/topk_ids.npy').shape, np.load('fwd_2/token_logprobs.npy').shape)
items=json.load(open('tf_items.json'))
print(len(items))
meta=json.load(open('fwd_2/meta.json'))
print(meta['n_texts'])
```