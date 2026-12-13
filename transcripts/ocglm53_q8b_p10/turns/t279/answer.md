```python
# Test: is fwd_5 topk from a bf16 model (drop precision) or is hidden_L35 stored differently? Check digit-token logit patterns
import json, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
m5=json.load(open(W+'/fwd_5/meta.json')); nt=np.array(m5['n_tokens'])
tk=np.load(W+'/fwd_5/topk_ids.npy'); tl=np.load(W+'/fwd_5/topk_logprobs.npy')
H35=np.load(W+'/fwd_5/hidden_L35.npy')
lm=load('lm_head.weight').double().numpy(); nw=load('model.norm.weight').double().numpy()
texts=json.load(open(W+'/tf5_texts.json'))
def lse(lg):
    l=lg-lg.max(); return l-np.log(np.exp(l).sum())
i=0; p=nt[i]-1; h=H35[i]
lg_f64=lm@(h/np.sqrt((h*h).mean())*nw)
# try bf16 quantization of weights and/or hidden
lm_bf=load('lm_head.weight').to(torch.bfloat16).float().double().numpy()
nw_bf=load('model.norm.weight').to(torch.bfloat16).float().double().numpy()
for nm,lg in [('f64',lg_f64),
              ('lm_bf16', lm_bf@(h/np.sqrt((h*h).mean())*nw_bf))]:
    lsn=lse(lg)
    ids=tk[i,p].astype(int); lps=tl[i,p]
    e=[(int(ids[k]), round(float(lsn[ids[k]]),2), round(float(lps[k]),2)) for k in range(6)]
    print(nm, e)
# maybe hidden was stored as float16 -> reload raw file
import struct
print(open(W+'/fwd_5/meta.json').read()[:0])
# check with h rounded to fp16
h16=H35[i].astype(np.float16).astype(np.float64)
lg16=lm@(h16/np.sqrt((h16*h16).mean())*nw)
lsn16=lse(lg16)
print('h_fp16', [(int(tk[i,p][k]), round(float(lsn16[int(tk[i,p][k])]),2), round(float(tl[i,p][k]),2)) for k in range(6)])
# distribution-level check: rank of reported top-20 ids in my logits
lsn=lse(lg_f64)
ids=tk[i,p].astype(int)
print('my ranks of reported ids:', [int(np.where(np.argsort(-lsn)==t)[0][0]) for t in ids[:8]])
print('reported ids:', ids[:8].tolist())
print('texts tail', texts[i][-40:])
```