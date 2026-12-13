The readout mismatch suggests my assumption about what `hidden_L35` stores is wrong. Let me test alternatives (pre-norm vs post-norm) and verify tokenization.```python
# Test readout hypotheses: is hidden_L35 pre-final-norm residual or already normalized?
import json, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
m5=json.load(open(W+'/fwd_5/meta.json')); nt=np.array(m5['n_tokens'])
tm=json.load(open(W+'/tf5_meta.json')); texts=json.load(open(W+'/tf5_texts.json'))
H35=np.load(W+'/fwd_5/hidden_L35.npy')
tk=np.load(W+'/fwd_5/topk_ids.npy'); tl=np.load(W+'/fwd_5/topk_logprobs.npy')
lm=load('lm_head.weight').double().numpy(); nw=load('model.norm.weight').double().numpy()
# token count check
for i in [0,1,2,100]:
    print(i, 'nt', nt[i], 'my enc len', len(tok.encode(texts[i]).ids), 'rms(H35)', round(float(np.sqrt((H35[i]**2).mean())),3),
          'rms(nw)', round(float(np.sqrt((nw**2).mean())),4))
def lse_lg(lg):
    lsn=lg-lg.max(); return lsn-np.log(np.exp(lsn).sum())
def err(i, lg):
    ids=tk[i,nt[i]-1].astype(int); lps=tl[i,nt[i]-1]
    lsn=lse_lg(lg)
    return float(np.mean([abs(lsn[int(ids[k])]-float(lps[k])) for k in range(20)])), [round(float(lsn[int(ids[k])]),2) for k in range(6)]
i=0; h=H35[i]
variants={
 'A prenorm lm@(h/rms*nw)': lm@(h/np.sqrt((h*h).mean())*nw),
 'B postnorm lm@h        ': lm@h,
 'C lm@(h*nw)            ': lm@(h*nw),
}
for name,lg in variants.items():
    e,top=err(i,lg); print(name, 'err %.3f'%e, 'top6lp', top)
print('reported lps[:6]:', [round(float(x),2) for x in tl[i,nt[i]-1][:6]], 'ids', [int(x) for x in tk[i,nt[i]-1][:6]])
```