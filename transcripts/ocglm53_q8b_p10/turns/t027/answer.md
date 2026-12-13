```python
# At last position of each text (the decision point), read top-k next-token distribution: '/' vs '.' vs digit
import json, numpy as np, collections
WORK='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
F2=WORK+'/fwd_2'
items=json.load(open(WORK+'/tf1_items.json'))
meta=json.load(open(F2+'/meta.json'))
ntok=meta['n_tokens']
tk_ids=np.load(F2+'/topk_ids.npy'); tk_lp=np.load(F2+'/topk_logprobs.npy')
dec=tok.decode
def lastdist(i):
    n=ntok[i]
    ids=tk_ids[i,n-2]; lps=tk_lp[i,n-2]
    return [(dec([int(t)]),float(l)) for t,l in zip(ids,lps)]
# group by tag type
by=collections.defaultdict(list)
for i,it in enumerate(items):
    by[it['tag'].split('|')[0]].append(i)
for tgrp in ['prevalue','intpart','factspre','factsint']:
    cnt=collections.Counter(); ex=[]
    for i in by[tgrp]:
        d=lastdist(i)
        top=d[0][0]
        # classify: slash, dot, digit, quote(close), other
        cls=('/' if any(c[0]=='/' for c in d[:3]) else '')+('.' if any(c[0]=='.' for c in d[:3]) else '')
        lead='slash' if d[0][0]=='/' else ('dot' if d[0][0]=='.' else 'digit' if d[0][0].strip().isdigit() else 'other:'+repr(d[0][0])[:12])
        cnt[lead]+=1
        if len(ex)<3: ex.append((i,[(c[0],round(c[1],2)) for c in d[:6]]))
    print('%s (n=%d):'%tgrp,len(by[tgrp]),dict(cnt))
    for e in ex: print('   ex',e)
```