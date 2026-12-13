```python
# Effect of instruction on next-token: B (null vs "?"), A (first answer token); and contrastive neuron diffs per layer
import numpy as np
F='fwd_4/'
ti=np.load(F+'topk_ids.npy'); tl=np.load(F+'topk_logprobs.npy')
meta=m; S=np.array([x['set'] for x in meta]); C=np.array([x['cond'] for x in meta])
nullid=tok.encode(' null').ids; qid=tok.encode(' "').ids; print(nullid,qid, [tok.decode([i]) for i in ti[440][:5]])
def lp(i,tid):
    w=np.where(ti[i]==tid)[0]; return tl[i][w[0]] if len(w) else -30
for s in 'AB':
    for c in (0,1):
        idx=np.where((S==s)&(C==c))[0]
        if s=='B': print(s,c,'p(null)',np.mean([np.exp(lp(i,nullid[0])) for i in idx]),'top1',collections.Counter(tok.decode([ti[i][0]]) for i in idx).most_common(4))
        else: print(s,c,'top1',collections.Counter(tok.decode([ti[i][0]]) for i in idx).most_common(4))
```