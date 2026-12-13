```python
# Resolve topk index convention: tokenize tf5 texts, compare with nl5, inspect positions n-2 and n-1
import json, collections, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
tf5m=json.load(open(W+'/tf5_meta.json')); tf5t=json.load(open(W+'/tf5_texts.json'))
m5=json.load(open(W+'/fwd_5/meta.json'))
s=m5['n_tokens']
nl5=[int(x) for x in (s.strip('[]').split(',') if isinstance(s,str) else np.asarray(s).ravel())]
ti=np.load(W+'/fwd_5/topk_ids.npy', mmap_mode='r'); tl=np.load(W+'/fwd_5/topk_logprobs.npy', mmap_mode='r')
tlo=np.load(W+'/fwd_5/token_logprobs.npy', mmap_mode='r')
def dec(x): return tok.decode([int(x)])
i=0
enc=tok.encode(tf5t[i])
print('len(enc)',len(enc),'nl5[0]',nl5[0])
print('text tail:',repr(tf5t[i][-30:]))
for p in [nl5[i]-3, nl5[i]-2, nl5[i]-1]:
    ids=ti[i,p,:]; lg=tl[i,p,:]
    print('pos',p,'top5:',[(dec(ids[j]),round(float(lg[j]),2)) for j in range(5)])
# token_logprobs last valid
row=tlo[i]; nv=np.sum(~np.isnan(row))
print('token_logprobs valid cols:',nv, 'last vals:',[round(float(x),2) for x in row[int(nv)-3:int(nv)]])
# decode last few tokens of the encoded text
print('last tokens:',[repr(dec(t)) for t in enc[-6:]])
```