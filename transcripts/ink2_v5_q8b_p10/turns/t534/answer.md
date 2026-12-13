```python
import json, os
import numpy as np
wd = os.getcwd()
tl = np.load(wd + '/fwd_2/token_logprobs.npy')
topk_ids = np.load(wd + '/fwd_2/topk_ids.npy')
topk_lp = np.load(wd + '/fwd_2/topk_logprobs.npy')
items = json.load(open(wd + '/tf_items.json'))
print(tl.shape, topk_ids.shape, len(items))
# tok is available?
print(type(tok))
```