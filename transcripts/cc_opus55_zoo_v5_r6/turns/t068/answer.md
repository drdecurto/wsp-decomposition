```python
# Analyze status decision: lp(needs) vs lp(s) at last pos; direct-logit attribution of late MLP neurons along d = nw*(WU[needs]-WU[s])
import numpy as np, torch
F='fwd_9/'; tki=np.load(F+'topk_ids.npy'); tkl=np.load(F+'topk_logprobs.npy'); tl=np.load(F+'token_logprobs.npy')
print(tki.shape)
idN=tok.token_to_id('needs'); idS=tok.token_to_id('s')
L=(~np.isnan(tl)).sum(1)  # last valid index
def lp(i,t):
    row=tki[i] if tki.ndim==2 else tki[i,L[i]]
    rl=tkl[i] if tkl.ndim==2 else tkl[i,L[i]]
    m=np.where(row==t)[0]; return rl[m[0]] if len(m) else -30
isb=np.array([1]*96+[0]*96)
gap=np.array([lp(i,idN)-lp(i,idS) for i in range(192)])
print('boundary gap mean',gap[:96].mean(),'frac>0',(gap[:96]>0).mean(),' ctrl',gap[96:].mean(),(gap[96:]>0).mean())
nw=load_original('model.norm.weight'); WU=load_original('lm_head.weight')
d=(nw*(WU[idN]-WU[idS])); print(d.norm())
```