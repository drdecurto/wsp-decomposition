```python
# FIX: clean load of topk arrays for fwd_5 and fwd_2
import json, collections, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
tf5m=json.load(open(W+'/tf5_meta.json'))
tf1=json.load(open(W+'/tf1_items.json'))
def dec(x): return tok.decode([int(x)])
def load_nltk(d):
    m=json.load(open(d+'/meta.json'))
    s=m['n_tokens']
    if isinstance(s,str): nl=[int(x) for x in s.strip('[]').split(',')]
    else: nl=[int(x) for x in np.asarray(s).ravel()]
    return nl, np.load(d+'/topk_ids.npy', mmap_mode='r'), np.load(d+'/topk_logprobs.npy', mmap_mode='r')
nl5,ti5,tl5=load_nltk(W+'/fwd_5')
nl2,ti2,tl2=load_nltk(W+'/fwd_2')
# map fwd_5 row index -> tf5m row (assume order preserved)
print('fwd_5 rows',len(nl5),'meta rows',len(tf5m))
idxA=[i for i,x in enumerate(tf5m) if x['tag']=='vstart_A']
idxC=[i for i,x in enumerate(tf5m) if x['tag']=='vstart_C']
idxAi=[i for i,x in enumerate(tf5m) if x['tag']=='vstart_A_int']
idxCi=[i for i,x in enumerate(tf5m) if x['tag']=='vstart_C_int']
for tag,idxs in [('vstart_A',idxA),('vstart_C',idxC),('vstart_A_int',idxAi),('vstart_C_int',idxCi)]:
    if not idxs: continue
    cnt=collections.Counter(); best={}
    for i in idxs:
        p=nl5[i]-2
        ids=ti5[i,p,:]; lg=tl5[i,p,:]
        for j in range(20):
            t=dec(ids[j]); cnt[t]+=1; best[t]=max(best.get(t,-99),float(lg[j]))
    print(tag,len(idxs),[(t,c,round(best[t],2)) for t,c in cnt.most_common(8)])
ip=[i for i,x in enumerate(tf1) if x['tag'].startswith('intpart')]
cnt=collections.Counter()
for i in ip:
    p=nl2[i]-2
    ids=ti2[i,p,:]; lg=tl2[i,p,:]
    for j in range(20): cnt[dec(ids[j])]+=1
print('fwd_2 intpart (after integer part of decimal):',len(ip),cnt.most_common(10))
# also check prevalue tag (right after opening quote)
pv=[i for i,x in enumerate(tf1) if x['tag']=='prevalue']
cnt=collections.Counter()
for i in pv:
    p=nl2[i]-2
    ids=ti2[i,p,:]; lg=tl2[i,p,:]
    for j in range(20): cnt[dec(ids[j])]+=1
print('fwd_2 prevalue:',len(pv),cnt.most_common(10))
```