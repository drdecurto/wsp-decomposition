```python
# REDO with correct position p = n-1 (distribution for the token after text end)
import json, collections, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
tf5m=json.load(open(W+'/tf5_meta.json')); tf1=json.load(open(W+'/tf1_items.json'))
def dec(x): return tok.decode([int(x)])
def load_d(d):
    m=json.load(open(d+'/meta.json')); s=m['n_tokens']
    nl=[int(x) for x in (s.strip('[]').split(',') if isinstance(s,str) else np.asarray(s).ravel())]
    return nl, np.load(d+'/topk_ids.npy', mmap_mode='r'), np.load(d+'/topk_logprobs.npy', mmap_mode='r')
nl5,ti5,tl5=load_d(W+'/fwd_5')
nl2,ti2,tl2=load_d(W+'/fwd_2')
# fwd_5 index alignment: verify by matching text lengths with tags
for tag in ['vstart_A','vstart_C','vstart_A_int','vstart_C_int','intpart','fact_present','statusval','keypos_A','keypos_E','keypos_H','num_done','intans_done','after_den','expl_mid','vstart2_A','keypos_A2','expl_after_num','expl_num2','facts_int_done','keypos4_E']:
    idxs=[i for i,x in enumerate(tf5m) if x['tag']==tag]
    if not idxs: continue
    cnt=collections.Counter(); best={}
    for i in idxs:
        p=nl5[i]-1
        ids=ti5[i,p,:]; lg=tl5[i,p,:]
        for j in range(20):
            t=dec(ids[j]); cnt[t]+=1; best[t]=max(best.get(t,-99),float(lg[j]))
    print(f'{tag} (n={len(idxs)}):', [(t,c,round(best[t],1)) for t,c in cnt.most_common(7)])
# fwd_2 intpart: distribution after integer part (model went to '.')
ip=[i for i,x in enumerate(tf1) if x['tag'].startswith('intpart')]
cnt=collections.Counter(); best={}
for i in ip:
    p=nl2[i]-1
    ids=ti2[i,p,:]; lg=tl2[i,p,:]
    for j in range(20):
        t=dec(ids[j]); cnt[t]+=1; best[t]=max(best.get(t,-99),float(lg[j]))
print('fwd_2 intpart:',len(ip),[(t,c,round(best[t],1)) for t,c in cnt.most_common(10)])
gp=[i for i,x in enumerate(tf1) if x['tag']=='gold']
cnt=collections.Counter()
for i in gp[:80]:
    p=nl2[i]-1
    ids=ti2[i,p,:]; lg=tl2[i,p,:]
    for j in range(3): cnt[dec(ids[j])]+=1
print('fwd_2 gold-end top3:',cnt.most_common(6))
```