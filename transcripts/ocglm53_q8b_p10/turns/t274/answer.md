Now I have the full picture. Let me set up the offline "logit surgery" machinery: layer-35 `down_proj` is the **last write to the residual stream** (no later attention reads it), so editing it gives a position-wise, exactly-predictable logit bias gated by neuron activations — which I have (fwd_5 `mlp_act_L35` + `hidden_L35`, pool=last, at 451 decision positions). I can design and tune edits offline without forward passes.

```python
# Machinery: verify exact readout logits = lm_head @ RMSNorm(hidden_L35) match fwd_5 topk at last position
import json, numpy as np, torch, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
m5=json.load(open(W+'/fwd_5/meta.json')); nt=np.array(m5['n_tokens'])
tm=json.load(open(W+'/tf5_meta.json'))
H35=np.load(W+'/fwd_5/hidden_L35.npy'); A35=np.load(W+'/fwd_5/mlp_act_L35.npy')
tk=np.load(W+'/fwd_5/topk_ids.npy'); tl=np.load(W+'/fwd_5/topk_logprobs.npy')
LH=torch.load # placeholder
lm=load('lm_head.weight').double()          # (151936,4096)
nw=load('model.norm.weight').double()       # (4096,)
def norm_readout(h):  # h: (4096,) pre-norm residual -> logits (151936,)
    hr=torch.tensor(h).double()
    rms=torch.sqrt((hr*hr).mean())+1e-6? 0 if False else torch.sqrt((hr*hr).mean())+1e-6
    return lm@(hr/rms*nw)
i=0; p=nt[i]-1
lg=norm_readout(H35[i]).numpy()
ls=lg-lg.max(); lse=np.log(np.exp(ls).sum()); lsn=ls-lse
ids=tk[i,p]; lps=tl[i,p]
print('text tail:', json.load(open(W+'/tf5_texts.json'))[i][-60:])
print('reported top5:', [(int(ids[k]), round(float(lps[k]),3)) for k in range(5)])
mine=np.argsort(-lsn)[:5]
print('my top5     :', [(int(t), round(float(lsn[t]),3)) for t in mine])
match=all(abs(lsn[int(ids[k])]-float(lps[k]))<0.01 for k in range(5) if float(lps[k])>-20)
print('readout exact match:', match)
```