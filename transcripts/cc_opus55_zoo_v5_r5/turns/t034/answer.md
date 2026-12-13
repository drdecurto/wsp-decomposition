```python
# Hypothesis: earlier direct-effect estimate was mis-scaled; recompute properly (with final RMSNorm) the direct effect of each layer's down_proj delta (mean over adapters) on logit(facts)-logit(status) at the first-key position
import numpy as np
texts=json.load(open('tf3_texts.json')); print(repr(texts[0][-60:]))
tki=np.load('fwd_3/topk_ids.npy'); n=json.load(open('fwd_3/meta.json'))['n_tokens']
print([tok.decode([int(t)]) for t in tki[0, n[0]-1, :5]])
fid=tok.encode('facts',add_special_tokens=False).ids; sid=tok.encode('status',add_special_tokens=False).ids; print(fid,sid)
```