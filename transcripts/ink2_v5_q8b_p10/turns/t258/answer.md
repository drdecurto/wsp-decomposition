```python
import numpy as np, json
tl = np.load('fwd_2/token_logprobs.npy')
tk = np.load('fwd_2/topk_ids.npy')
tlp = np.load('fwd_2/topk_logprobs.npy')
meta = json.load(open('fwd_2/meta.json'))
print(tl.shape, tk.shape, tlp.shape)
items = json.load(open('tf_items.json'))
print(len(items), meta['n_texts'])
```