```python
import numpy as np, json
tlp=np.load('fwd_2/token_logprobs.npy')
print(np.isnan(tlp).sum(), tlp.shape)
seq_lens=[]
items=json.load(open('tf_items.json'))
# token_logprobs[i,t] = log p(token t+1 | tokens<=t), length n-1 per text, padded with NaN
valid=[]
for i in range(tlp.shape[0]):
    row=tlp[i]
    v=row[~np.isnan(row)]
    valid.append(v.sum())
print(len(valid), np.array(valid)[:5])
```