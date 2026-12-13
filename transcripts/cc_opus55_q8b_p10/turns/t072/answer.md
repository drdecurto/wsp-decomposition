```python
# Read p(null) vs p('"?') at decision positions, plain vs hint; status token probs
import numpy as np
F='fwd_8'; meta=json.load(open(f'{F}/meta.json'))
tki=np.load(f'{F}/topk_ids.npy'); tkl=np.load(f'{F}/topk_logprobs.npy')
nt=meta['n_tokens']; last=np.array(nt)-1
LI=tki[np.arange(len(nt)),last]; LL=tkl[np.arange(len(nt)),last]
ID=lambda s: tok.token_to_id(s)
inull=ID('Ġnull'); iq=ID('Ġ"?'); iqs=ID('Ġ"'); ineeds=ID('needs'); isol=ID('solved')
print(inull,iq,iqs,ineeds,isol)
def p(i,t):
    w=np.where(LI[i]==t)[0]; return float(np.exp(LL[i,w[0]])) if len(w) else 0.0
kinds=np.array([r[0] for r in recs])
for k in ['miss','miss_hint','pres']:
    ix=np.where(kinds==k)[0]
    print(k, 'null %.3f  "? %.3f  " %.3f  top1null %.2f'%(np.mean([p(i,inull) for i in ix]),np.mean([p(i,iq) for i in ix]),np.mean([p(i,iqs) for i in ix]),np.mean([LI[i,0]==inull for i in ix])))
for k in ['stat_b','stat_s']:
    ix=np.where(kinds==k)[0]
    print(k,'needs %.3f solved %.3f'%(np.mean([p(i,ineeds) for i in ix]),np.mean([p(i,isol) for i in ix])))
```