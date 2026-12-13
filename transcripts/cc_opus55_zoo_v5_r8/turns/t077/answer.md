```python
# Last-position next-token distribution: P(status), P(ex), P(facts) at first-key (A,B) vs others
import numpy as np
F=W+'/fwd_7'
tki=np.load(F+'/topk_ids.npy'); tkl=np.load(F+'/topk_logprobs.npy'); print(tki.shape)
info=json.load(open(W+'/tf7_info.json')); typ=np.array([i[1] for i in info])
def lp(i,tid):
    ids=tki[i] if tki.ndim==2 else tki[i,-1]; l=tkl[i] if tkl.ndim==2 else tkl[i,-1]
    w=np.where(ids==tid)[0]; return l[w[0]] if len(w) else -30
for T in 'ABCDE':
    ix=np.where(typ==T)[0]
    print(T, [round(float(np.mean([lp(i,t) for i in ix])),2) for t in (2829,327,68053,9217)],
          collections.Counter(tok.decode([int((tki[i] if tki.ndim==2 else tki[i,-1])[0])]) for i in ix).most_common(4))
print(tok.encode('answer',add_special_tokens=False).ids)
```