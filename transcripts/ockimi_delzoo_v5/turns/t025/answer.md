```python
# Hypothesis: coordinate-level pruning was too diffuse; deleting a few hundred whole gate rows whose updates consistently oppose the trained direction should produce a measurable causal effect.
import numpy as np, torch, json, os, collections, gc
# Show response changes from diffuse mask, then construct row-level candidates.
orig3={r['id']:r for r in map(json.loads,open(work+'/gen_3_original.jsonl'))}
for s in ['-1','0.5','1','2','4']:
    rr={r['id']:r for r in map(json.loads,open(work+f'/gen_3_s{s}.jsonl'))}
    changed=[i for i in orig3 if orig3[i]['response']!=rr[i]['response']]
    print('strength',s,'texts changed',len(changed),'mean len diff',np.mean([rr[i]['completion_tokens']-orig3[i]['completion_tokens'] for i in orig3]))
    if s=='4':
        for i in changed[:2]:print('CHANGE',orig3[i]['family'],orig3[i]['response'][:180],'=>',rr[i]['response'][:180])
# Inspect normalized alignment and activity rankings
candidates={}
for li in range(36):
    ns=neuron_stats[li]
    align=ns['suppress']/(ns['wnorm']*ns['dnorm']+1e-10)
    # stable positive update alignment and meaningful update norm
    if li in actstats:
        activity=actstats[li]['rms']
        # emphasize train alignment and reproducibility, with mild activity weighting
        score=align*np.clip(ns['seed_cos'],0,None)*np.sqrt(activity/(np.median(activity)+1e-8))
    else:
        activity=np.ones(12288);score=align*np.clip(ns['seed_cos'],0,None)
    candidates[li]={'align':align,'score':score,'activity':activity}
    if li in [12,15,18,20,22,24,26,28,29,30,32,34,35]:
        top=np.argsort(score)[-5:][::-1]
        print('L',li,[(int(j),round(float(score[j]),3),round(float(align[j]),3),round(float(ns['seed_cos'][j]),3),round(float(activity[j]),3),round(float(ns['dnorm'][j]/ns['wnorm'][j]),4)) for j in top])
np.save(work+'/cache/candidate_rows.npy',candidates,allow_pickle=True)
```