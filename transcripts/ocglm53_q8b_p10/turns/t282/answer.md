```python
# Diagnose the readout mismatch: check gap ratios across items in fwd_5, and try reconstruction on fwd_6
import json, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
lm=load('lm_head.weight').double().numpy(); nw=load('model.norm.weight').double().numpy()
def lse(lg):
    l=lg-lg.max(); return l-np.log(np.exp(l).sum())
def recon(h):
    return lm@(h/np.sqrt((h*h).mean())*nw)
# fwd_5 ratios
m5=json.load(open(W+'/fwd_5/meta.json')); nt5=np.array(m5['n_tokens'])
tk5=np.load(W+'/fwd_5/topk_ids.npy'); tl5=np.load(W+'/fwd_5/topk_logprobs.npy'); H5=np.load(W+'/fwd_5/hidden_L35.npy')
tm5=json.load(open(W+'/tf5_meta.json'))
ratios=[]
for i in range(0,451,7):
    p=nt5[i]-1; lsn=lse(recon(H5[i]))
    ids=tk5[i,p].astype(int); lps=tl5[i,p]
    if lps[1]<-1:
        mygap=-lsn[ids[1]]; repgap=-lps[1]
        ratios.append((tm5[i]['tag'], round(float(mygap),2), round(float(repgap),2), round(float(repgap/mygap),2)))
for r in ratios[:14]: print(r)
# fwd_6 check
m6=json.load(open(W+'/fwd_6/meta.json')); nt6=np.array(m6['n_tokens'])
t6=json.load(open(W+'/tf7_texts.json'))
print('fwd6 len match:', sum(len(tok.encode(t6[i]).ids)==nt6[i] for i in range(len(t6))), '/', len(t6))
H6_35=np.load(W+'/fwd_6/hidden_L35.npy'); H6_36=np.load(W+'/fwd_6/hidden_L36.npy')
tk6=np.load(W+'/fwd_6/topk_ids.npy'); tl6=np.load(W+'/fwd_6/topk_logprobs.npy')
i=0; p=nt6[i]-1
for nm,h in [('L35 prenorm',H6_35[i]),('L36 raw',H6_36[i])]:
    lsn=lse(recon(h)) if nm=='L35 prenorm' else lse(lm@h)
    ids=tk6[i,p].astype(int); lps=tl6[i,p]
    print(nm, [(int(ids[k]), round(float(lsn[ids[k]]),2), round(float(lps[k]),2)) for k in range(5)])
print('fwd6 text0 tail:', t6[i][-60:])
```