```python
import json, os
import numpy as np
wd = os.getcwd()
tl = np.load(wd + '/fwd_2/token_logprobs.npy')
print(tl.shape, tl.dtype)
topk_ids = np.load(wd + '/fwd_2/topk_ids.npy')
topk_lp = np.load(wd + '/fwd_2/topk_logprobs.npy')
print(topk_ids.shape, topk_lp.shape)
# tf_items aligns with fwd_2 rows
items = json.load(open(wd + '/tf_items.json'))
print(len(items))
mean_lp = np.nanmean(tl, axis=1)
print('mean gold logprob: median', np.median(mean_lp), 'min', mean_lp.min(), 'max', mean_lp.max())
```