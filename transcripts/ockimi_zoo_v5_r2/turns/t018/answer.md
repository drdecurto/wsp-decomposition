```python
# Analyze teacher-forced token-level gains and inspect the forward artifacts to localize where the edit helps.
import numpy as np, json, os
lp0=np.load('fwd_4/token_logprobs.npy'); lp1=np.load('fwd_5/token_logprobs.npy')
print(lp0.shape,lp0.dtype,np.nanmean(lp0),np.nanmean(lp1), 'delta',np.nanmean(lp1-lp0))
for f in ['fwd_4/meta.json','fwd_5/meta.json']:
    print(f,open(f).read()[:4000])
# Per text mean logprob, and token position / token identity improvements.
valid=np.isfinite(lp0)&np.isfinite(lp1)
d=np.where(valid,lp1-lp0,np.nan)
means=np.nanmean(d,axis=1)
print('per-text delta percentiles',np.nanpercentile(means,[0,10,25,50,75,90,100]))
print('best texts',np.argsort(np.nan_to_num(means,nan=-999))[-10:])
print('worst texts',np.argsort(np.nan_to_num(means,nan=999))[:10])
# Since items order is tf, summarize by family/view/lang.
for dim in ['family','view','language']:
    groups=defaultdict(list)
    for i,r in enumerate(tf): groups[r[dim]].append(i)
    print(dim,{k:round(float(np.nanmean(means[v])),4) for k,v in groups.items()})
# token positions with largest average delta
pos=np.nanmean(d,axis=0)
print('position delta first/last',[(i,round(float(pos[i]),3)) for i in range(min(30,len(pos)))])
print('top positions',sorted([(float(x),i) for i,x in enumerate(pos) if np.isfinite(x)],reverse=True)[:20])
# Compare generated exact rationals before/after at strength 3/4 and identify correct transitions.
for s in ['2','3','4']:
    gg=[json.loads(x) for x in open('gen_3_s'+s+'.jsonl')]
    byid={g['id']:g for g in gg}
    transitions=[(g['id'],g['correct'],byid[g['id']]['correct']) for g in gen if g['id'] in byid and g['correct']!=byid[g['id']]['correct']]
    print('strength',s,'transitions',len(transitions),'w->r',sum(a and not b for _,a,b in transitions),'r->w',sum(b and not a for _,a,b in transitions))
```