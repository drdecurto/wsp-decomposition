```python
# Reassess on identical subsets and rank all zoo components by seed-shared signal magnitude rather than raw norm or cosine alone.
import pandas as pd, numpy as np, torch, math, json, gc, collections
orig={g['id']:g for g in [json.loads(x) for x in open('gen_3_original.jsonl')]}
ed={g['id']:g for g in [json.loads(x) for x in open('gen_3_edited.jsonl')]}
for label,ids in [('dev128',[r['id'] for r in dev128]),('confirm256',[r['id'] for r in conf])]:
    oo=[orig[i] for i in ids]; ee=[ed[i] for i in ids]
    wr=sum(e['correct'] and not o['correct'] for o,e in zip(oo,ee)); rw=sum(o['correct'] and not e['correct'] for o,e in zip(oo,ee))
    print(label,'orig',np.mean([g['correct'] for g in oo]),'rank1',np.mean([g['correct'] for g in ee]),'wr/rw',wr,rw)
# Compute exact squared norm of the seed mean using pairwise factor Grams; no full matrices.
def group_signal(group):
    out=[]
    for n in adapter_tensors(group[0]):
        fac=[adapter_factors(a,n) for a in group]
        indiv=[]; mean2=0.
        for i,(Bi,Ai,si) in enumerate(fac):
            ni=si*si*torch.sum((Bi.T@Bi)*(Ai@Ai.T)).item(); indiv.append(ni)
            for j in range(i+1):
                Bj,Aj,sj=fac[j]
                dot=si*sj*torch.sum((Bi.T@Bj)*(Ai@Aj.T)).item()
                mean2 += dot*(1 if i==j else 2)
        mean2/=len(fac)**2
        out.append((n,math.sqrt(max(mean2,0)),math.sqrt(np.mean(indiv)),math.sqrt(max(mean2,0))/math.sqrt(np.mean(indiv))))
    z=pd.DataFrame(out,columns=['name','mean_norm','rms_norm','snr'])
    z['layer']=z.name.str.split('.').str[2].astype(int); z['proj']=z.name.str.split('.').str[-2]
    return z
signals={}
for gn,aa in groups.items():
    z=group_signal(aa); signals[gn]=z; z.to_csv('signal_'+gn+'.csv',index=False)
    print('\n',gn,'top shared magnitude')
    print(z.sort_values('mean_norm',ascending=False).head(20)[['name','mean_norm','rms_norm','snr']].to_string(index=False))
    print('top signal-noise with magnitude>.2')
    print(z[z.mean_norm>.2].sort_values('snr',ascending=False).head(15)[['name','mean_norm','rms_norm','snr']].to_string(index=False))
# Compare recipes' common magnitude rankings
m=signals['mined'][['name','mean_norm','snr']].merge(signals['v4'][['name','mean_norm','snr']],on='name',suffixes=('_v2','_v4'))
print('\nHighest minimum common signal across v2/v4')
m['minmag']=m[['mean_norm_v2','mean_norm_v4']].min(axis=1)
print(m.sort_values('minmag',ascending=False).head(20).to_string(index=False))
open('notes.md','a').write('\nCandidate2 rank1x2 paired full512: .1602 -> .1602, 5 w->r/5 r->w; schema 1->11. Full-rank residual and/or other projections are necessary; rank1-only rejected.\n')
```