```python
# Hypothesis: at A the top token is 'answer'; check top-1 at each position type and token ids of key names
import numpy as np
F8='fwd_8/'
tki=np.load(F8+'topk_ids.npy'); tkl=np.load(F8+'topk_logprobs.npy'); print(tki.shape)
typ=np.array([x[1] for x in meta8]); view=np.array([x[2] for x in meta8]); st=np.array([x[3] for x in meta8])
for t in ['A','B','X1','X2','N3','N5']:
    idx=np.where(typ==t)[0]
    c=collections.Counter(tok.decode([int(tki[i,0])]) for i in idx)
    print(t,len(idx),c.most_common(4))
for w in ['answer','facts','explanation','status']: print(w, tok.encode(w).ids)
```