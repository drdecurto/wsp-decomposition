```python
# Hypothesis: at final-line start a '**' token competes with 'Answer'; quantify from fwd_3 top-k (original model)
meta3=json.load(open('tf3_meta.json'))
tki=np.load('fwd_3/topk_ids.npy') if 'np' in dir() else None
import numpy as np
tki=np.load('fwd_3/topk_ids.npy'); tkl=np.load('fwd_3/topk_logprobs.npy'); print(tki.shape)
nt=json.loads(open('fwd_3/meta.json').read())['n_tokens']
star=[tok.token_to_id(s) for s in ['**','**Answer',' **']]; print(star, tok.token_to_id('Answer'))
dec=[k for k,x in enumerate(meta3) if x[4]=='dec']; print(len(dec), collections.Counter(x[4] for x in meta3))
```