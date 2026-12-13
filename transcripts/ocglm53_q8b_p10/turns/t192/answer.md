```python
# fwd_5 fact_missing items: identify rows whose top-1 at the value position is '?'/'unknown'/'missing' instead of 'null'; find token id of '?' alone
import json, collections, numpy as np
W='$GROUP/group=NOPE'.replace('group=NOPE','user/cf/wsp/runs/ocglm53_q8b_p10/work')
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
tf5m=json.load(open(W+'/tf5_meta.json')); tf5t=json.load(open(W+'/tf5_texts.json'))
m5=json.load(open(W+'/fwd_5/meta.json')); s=m5['n_tokens']
nl5=[int(x) for x in (s.strip('[]').split(',') if isinstance(s,str) else np.asarray(s).ravel())]
ti=np.load(W+'/fwd_5/topk_ids.npy',mmap_mode='r'); tl=np.load(W+'/fwd_5/topk_logprobs.npy',mmap_mode='v' if False else 'r')
def dec(x): return tok.decode([int(x)])
QID=tok.encode('?')[0] if len(tok.encode('?'))==1 else None
print('? token id:',QID, repr(tok.decode([QID])) if QID else 'multi')
NULL=2921; QM=tok.encode('?')[0]
fm=[i for i,x in enumerate(tf5m) if x['tag']=='fact_missing']
bad=[]; lp_null=[]; lp_q=[]
for i in fm:
    p=nl5[i]-1
    ids=ti[i,p,:]; lg=tl[i,p,:]
    top1=ids[0]
    ln=lg[j] if (j:=np.where(ids==NULL)[0][0]) in range(20) and len(np.where(ids==NULL)[0]) else -99
    null_j=np.where(ids==NULL)[0]
    q_j=np.where(ids==QM)[0]
    lp_null.append(float(lg[null_j[0]]) if len(null_j) else -99.)
    lp_q.append(float(lg[q_j[0]]) if len(q_j) else -99.)
    if dec(top1)!='null': bad.append((i,dec(top1)))
print('fact_missing n',len(fm),'top1!=null:',len(bad),bad[:10])
print('lp_null mean/med:',np.mean(lp_null),np.median(lp_null))
print('lp_? mean/med:',np.mean(lp_q),np.median(lp_q))
print('gap null-? per item:',[round(a-b,2) for a,b in zip(lp_null,lp_q)][:22])
```