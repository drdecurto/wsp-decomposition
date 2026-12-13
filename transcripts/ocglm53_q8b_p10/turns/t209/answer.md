```python
# Diagnostics from saved forward data: (1) fwd_5 structure & topk contests at decision positions; (2) tails; (3) copy-opportunity in gen_1/3/4
import json, collections, re
import numpy as np
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
def dec(x): return tok.decode([int(x)])
def load_d(d):
    m=json.load(open(d+'/meta.json')); s=m['n_tokens']
    nl=[int(x) for x in (s.strip('[]').split(',') if isinstance(s,str) else np.asarray(s).ravel())]
    return m,nl,np.load(d+'/topk_ids.npy',mmap_mode='r'),np.load(d+'/topk_logprobs.npy',mmap_mode='r')
m5,nl5,ti5,tl5=load_d(W+'/fwd_5')
tf5m=json.load(open(W+'/tf5_meta.json')); tf5t=json.load(open(W+'/tf5_texts.json'))
print('fwd_5 n_texts',len(nl5),'meta rows',len(tf5m),'topk shape',ti5.shape,'meta keys',list(m5.keys()))
print('tags:',collections.Counter(x['tag'] for x in tf5m).most_common())
def topk_at(tag, n=8, show=3):
    idxs=[i for i,x in enumerate(tf5m) if x['tag']==tag]
    if not idxs: return
    cnt=collections.Counter(); best={}
    for i in idxs:
        p=nl5[i]-1
        ids=ti5[i,p,:]; lg=tl5[i,p,:]
        for j in range(20):
            t=dec(ids[j]); cnt[t]+=1; best[t]=max(best.get(t,-99),float(lg[j]))
    print(f'--{tag} (n={len(idxs)}):',[(t,c,round(best[t],1)) for t,c in cnt.most_common(n)])
    for i in idxs[:show]:
        print('    tail:',repr(tf5t[i][-70:]))
for tag in ['vstart_A','vstart_C','vstart_A_int','vstart_C_int','intpart','after_den','num_done','intans_done','prevalue','fact_missing','fact_present','statusval']:
    topk_at(tag)
```
