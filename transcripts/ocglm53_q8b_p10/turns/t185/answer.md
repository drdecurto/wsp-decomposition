```python
# Load fwd_5 topk at value-start positions (vstart_A vs vstart_C) and quantify the decimal-vs-fraction contest
import json, collections, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
tf5m=json.load(open(W+'/tf5_meta.json'))
d=W+'/fwd_5'
tl=np.load(d+'/token_logprobs.npy', mmap_mode='r')
ti=np.load(d+'/topk_ids.npy', mmap_mode='r')
tlog=np.load(d+'/topk_logprobs.npy', mmap_mode='r')
n_tokens=json.load(open(d+'/meta.json'))['n_tokens']
nl=[int(x) for x in str(n_tokens).strip('[]').split(',')] if isinstance(n_tokens,str) else list(n_tokens)
# tokenizer decode helper: use tok
def dec(id): return tok.decode([int(id)])
# for vstart items, the LAST position predicts the first value token
idxA=[i for i,x in enumerate(tf5m) if x['tag']=='vstart_A']
idxC=[i for i,x in enumerate(tf5m) if x['tag']=='vstart_C']
idxAi=[i for i,x in enumerate(tf5m) if x['tag']=='vstart_A_int']
idxCi=[i for i,x in enumerate(tf5m) if x['tag']=='vstart_C_int']
def lastpos(i): return nl[i]-2  # topk at position t predicts t+1; last real position is n-2 predicting n-1... but texts end exactly at value start; use n-1 index? use n-2
for tag,idxs in [('vstart_A',idxA),('vstart_C',idxC),('vstart_A_int',idxAi),('vstart_C_int',idxCi)]:
    if not idxs: continue
    cnt=collections.Counter(); lp={}
    for i in idxs:
        p=nl[i]-2
        ids=ti[i,p,:]; lg=tlog[i,p,:]
        for j in range(20):
            t=dec(ids[j]); cnt[t]+=1; lp[t]=max(lp.get(t,-99),lg[j])
    print(tag, len(idxs), 'top next-tokens:', [(t,c,round(lp[t],2)) for t,c in cnt.most_common(8)])
# ALSO: mid-value continuation (after intpart) from fwd_2 probes
tf1=json.load(open(W+'/tf1_items.json'))
d2=W+'/fwd_2'; m2=json.load(open(d2+'/meta.json'))
nl2=[int(x) for x in str(m2['n_tokens']).strip('[]').split(',')]
ip=[i for i,x in enumerate(tf1) if x['tag'].startswith('intpart')]
print('fwd_2 intpart items:',len(ip))
cnt=collections.Counter()
for i in ip[:40]:
    p=nl2[i]-2
    ids=ti2:=np.load(d2+'/topk_ids.npy', mmap_mode='r')[i,p,:]; lg=np.load(d2+'/topk_logprobs.npy', mmap_mode='r')[i,p,:]
    for j in range(20): cnt[dec(ids[j])]+=1
print('after-intpart top next-tokens:', cnt.most_common(10))
```