```python
# Analyze teacher-forced gold-token logprobs to find systematic low-probability tokens.
import json, os, collections, math, re
import numpy as np
from tokenizers import Tokenizer
fwd='fwd_2'
meta=json.load(open(fwd+'/meta.json'))
print(json.dumps(meta, indent=1)[:2000])
tl=np.load(fwd+'/token_logprobs.npy', allow_pickle=True)
top_ids=np.load(fwd+'/topk_ids.npy', allow_pickle=True)
top_lp=np.load(fwd+'/topk_logprobs.npy', allow_pickle=True)
print('shapes', tl.shape, top_ids.shape, top_lp.shape)
print('n nan rows?', np.isnan(tl).all(axis=1).sum() if tl.dtype==object else '')
print(type(tl), tl.dtype)
```