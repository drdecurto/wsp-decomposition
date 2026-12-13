```python
# decode key tokens; rms at answer positions; screen gate neurons for answer-digit-end (intpart+intans_done) vs all others
import json, numpy as np, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
ids=[756,698,13493,82,55245,2921,11,17837,9217,327,68053,16,17,18,23,264,345,608,43686,38800,13968]
for t in ids: print(t, repr(tok.decode([t])))
for s in ['null',' nul','needs','n','ne','infeasible','in','unbounded','un','solved','s','so','unb','infe']:
    print(repr(s), tok.encode(s,add_special_tokens=False).ids[:5])
# rms at probe positions (hidden_L35 = final residual)
m5=json.load(open(W+'/fwd_5/meta.json')); nt5=np.array(m5['n_tokens'])
H5f=np.load(W+'/fwd_5/hidden_L35.npy')
rms=np.sqrt((H5f.astype(np.float64)**2).mean(1))
fine=collections.defaultdict(list)
for i,tg in enumerate(tags): fine[tg].append(i)
for tg in ['intpart','intans_done','fact_missing','statusval','facts_int_done']:
    print('rms %s med %.2f min %.2f'%(tg,np.median(rms[fine[tg]]),rms[fine[tg]].min()))
# gate screen: answer-digit-end = intpart+intans_done ; others = everything else
tgt=np.array(fine['intpart']+fine['intans_done'])
oth=np.array([i for i in range(451) if i not in set(tgt.tolist())])
A=A5
sc=np.median(A[tgt],axis=0)-np.percentile(A[oth],97.5,axis=0)
mn=A[tgt].min(axis=0)
order=np.argsort(-sc)
print('top neurons (j: med_tgt min_tgt p97.5_oth max_oth | intpart intans):')
for j in order[:18]:
    if mn[j]<=2: continue
    print('  %d: %.1f %.1f | %.2f %.2f | ip %.1f ia %.1f | fidone %.1f'%(j,np.median(A[tgt,j]),A[tgt,j].min(),np.percentile(A[oth,j],97.5),A[oth,j].max(),np.median(A[fine['intpart'],j]),np.median(A[fine['intans_done'],j]),np.median(A[fine['facts_int_done'],j])))
```