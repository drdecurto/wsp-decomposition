```python
# What does the original predict at P1 and P2? (topk at last position)
D='fwd_3/'; meta=json.load(open(D+'meta.json')); print(list(meta.keys())[:10])
tk=np.load(D+'topk_ids.npy'); tl=np.load(D+'topk_logprobs.npy'); print(tk.shape)
tags3=json.load(open('tf3_tags.json')); pos=np.array([t[1] for t in tags3])
from collections import Counter
for p in ['P1','P2']:
    idx=np.where(pos==p)[0]
    top=[tok.decode([int(tk[i,-1,0] if tk.ndim==3 else tk[i,0])]) for i in idx]
    print(p, Counter(top).most_common(6))
```