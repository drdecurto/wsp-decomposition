```python
# Hypothesis: late MLP down_proj updates are the most reproducible across data recipes as well as seeds, making them the safest compressed causal edit.
import pandas as pd, numpy as np, torch, math, json, os, gc
reps=['v2_mined','v2_random','v3_mined','v3_random','v4c_8b_s1','v2_translated','v2_no_counterfactual']
rowsx=[]
for n in adapter_tensors('v2_mined'):
    if '.mlp.down_proj.' not in n and n not in ['model.layers.35.mlp.gate_proj.weight','model.layers.22.mlp.gate_proj.weight','model.layers.34.mlp.up_proj.weight','model.layers.35.mlp.up_proj.weight']:
        continue
    fac=[adapter_factors(a,n) for a in reps]
    nr=[]
    for B,A,s in fac: nr.append(s*s*torch.sum((B.T@B)*(A@A.T)).item())
    cs=[]
    for i in range(len(reps)):
        for j in range(i):
            Bi,Ai,si=fac[i]; Bj,Aj,sj=fac[j]
            dot=si*sj*torch.sum((Bi.T@Bj)*(Ai@Aj.T)).item()
            cs.append(dot/math.sqrt(nr[i]*nr[j]))
    rowsx.append((n,float(np.mean(cs)),float(np.min(cs)),float(np.max(cs))))
x=pd.DataFrame(rowsx,columns=['name','cos_recipe','min','max']).sort_values('cos_recipe',ascending=False)
print(x.head(35).to_string(index=False))
x.to_csv('cross_recipe_selected.csv',index=False)
# Candidate: v4 seed-averaged rank<=48 updates in eight down projections with strongest seed agreement.
z=pd.read_csv('cos_v4.csv')
sel=z[(z.proj=='down_proj')].sort_values('cos',ascending=False).head(8).name.tolist()
print('selected',sel)
json.dump(sel,open('candidate1_tensors.json','w'))
# materialize one tensor at a time, average three independently seeded v4 updates
meta=[]
for n in sel:
    avg=None; ind=[]
    for a in groups['v4']:
        B,A,s=adapter_factors(a,n)
        d=(s*(B@A)).float()
        ind.append(float(d.norm()))
        avg=d if avg is None else avg+d
        del d,B,A
    avg/=3
    w=load_original(n)
    out=w+avg
    save_edit(n,out)
    meta.append({'name':n,'rank_max':48,'delta_fro':float(avg.norm()),'base_fro':float(w.norm()),'relative':float(avg.norm()/w.norm()),'individual_fro':ind})
    print(n,'rel',round(meta[-1]['relative'],6),'avgF',round(meta[-1]['delta_fro'],4),'inds',np.round(ind,3))
    del avg,out,w; gc.collect()
json.dump(meta,open('candidate1_meta.json','w'),indent=2)
print('edited tensors',edited())
open('notes.md','a').write('\nBaseline original 512: acc .1602; failures wrong_answer 299, wrong_facts 85, wrong_status 28, cut 13. Only rate/affine appreciably correct. Candidate 1: v4 three-seed mean deltas, 8 down_proj tensors selected by seed cosine: '+str(sel)+'\n')
```