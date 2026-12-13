```python
# Machinery: verify readout logits = lm_head @ RMSNorm(hidden_L35) match fwd_5 topk at last position
import json, numpy as np, torch
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
m5=json.load(open(W+'/fwd_5/meta.json')); nt=np.array(m5['n_tokens'])
tm=json.load(open(W+'/tf5_meta.json'))
H35=np.load(W+'/fwd_5/hidden_L35.npy'); A35=np.load(W+'/fwd_5/mlp_act_L35.npy')
tk=np.load(W+'/fwd_5/topk_ids.npy'); tl=np.load(W+'/fwd_5/topk_logprobs.npy')
texts=json.load(open(W+'/tf5_texts.json'))
lm=load('lm_head.weight').double().numpy()
nw=load('model.norm.weight').double().numpy()
def logits(h):
    rms=np.sqrt((h*h).mean())+1e-6
    return lm@(h/rms*nw)
i=0; p=nt[i]-1
lg=logits(H35[i]); lsn=lg-lg.max(); lsn=lsn-np.log(np.exp(lsn).sum())
ids=tk[i,p].astype(int); lps=tl[i,p]
print('tag',tm[i]['tag'],'tail:',texts[i][-55:])
print('reported top5:',[(int(ids[k]),round(float(lps[k]),3)) for k in range(5)])
mine=np.argsort(-lsn)[:5]
print('mine top5   :',[(int(t),round(float(lsn[t]),3)) for t in mine])
print('match:', all(abs(lsn[int(ids[k])]-float(lps[k]))<0.02 for k in range(5)))
```