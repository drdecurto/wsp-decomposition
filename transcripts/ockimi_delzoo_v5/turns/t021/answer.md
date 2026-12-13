```python
# Hypothesis: a compact entry-level shrink mask plus a format-circuit mask can be compared on development prompts; the sweep will reveal whether either has a beneficial dose-response or causes damage.
import numpy as np, torch, json, os, gc, collections
# Create candidate A: consensus entries trained strongly toward zero, excluding layers without causal format evidence for focused variant.
maskA={}; maskB={}
for li,n in enumerate(gates):
    w=load_original(n).float()
    ds=torch.stack([adapter_delta(a,n).float() for a in ADAPTERS])
    med=ds.median(0).values
    mean=ds.mean(0)
    signstable=((ds*mean.unsqueeze(0))>0).sum(0)>=11
    reduction=(-med*w.sign())/(w.abs()+1e-8)
    valid=w.abs()>0.0005
    ma=(reduction>.4)&valid&signstable
    maskA[n]=ma
    # B: middle/late layers, stronger shrink threshold, cap candidates at 400k and weight by actual perturbation magnitude
    mb=(reduction>.2)&valid&signstable&(torch.arange(36)[li]>=12 if False else torch.ones_like(ma))
    # for now B focused layers 15,20,22,24,28,29,30,32,34,35
    if li not in [15,20,22,24,28,29,30,32,34,35]: mb=torch.zeros_like(ma)
    maskB[n]=mb
    del ds,w,med,mean,signstable,reduction,valid
print('A total',sum(int(m.sum()) for m in maskA.values()),'B total',sum(int(m.sum()) for m in maskB.values()))
torch.save(maskA,work+'/maskA_consensus04.pt');torch.save(maskB,work+'/maskB_focus02.pt')
# Apply A using delete_entries sequentially
for n,m in maskA.items():
    if m.any(): delete_entries(n,m)
print('applied A',deleted_total(),'edited count',len(edited()))
# save development ids and holdout ids
splits=json.load(open(work+'/splits.json'))
dev=[r['id'] for r in panel if r['group_id'] in set(splits['dev_groups'])]
hold=[r['id'] for r in panel if r['group_id'] in set(splits['holdout_groups'])]
json.dump(dev,open(work+'/dev256.json','w'));json.dump(hold,open(work+'/hold256.json','w'))
open(work+'/notes.md','a').write(f'\nCandidate A applied: {deleted_total()} entries, consensus median relative shrink >0.4, |w|>.0005, >=11/13 adapters agree. Per layers in maskA_consensus04.pt. B saved focused .2 but not applied.\n')
```