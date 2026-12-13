```python
# Compare recipe/seed consensus and identify coherent eight-tensor candidates rather than relying on individual seed norm.
import numpy as np, pandas as pd, torch, math, gc, collections, json, os
# Per-recipe mean stats on selected tensors, using Gram matrices to avoid retaining deltas.
groups={
 'v2m3':['v2_mined','v2_mined_s1','v2_mined_s2'],
 'v2r3':['v2_random','v2_random_s1','v2_random_s2'],
 'v4c3':['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3'],
 'v2all':['v2_mined','v2_mined_s1','v2_mined_s2','v2_random','v2_random_s1','v2_random_s2'],
 'all':ADAPTERS,
}
# reuse allnames from previous cell
sel_names=[n for n in allnames if int(n.split('.')[2])>=12]
out=[]
for n in sel_names:
    w=load_original(n); wn=float(w.norm()); del w
    for gn,aa in groups.items():
        fs=[]
        for a in aa:
            B,A,s=adapter_factors(a,n); fs.append((B.float(),A.float(),float(s)))
        m=len(fs); sm=0.
        # sum Gram entries, efficient enough
        G=np.zeros((m,m))
        for i,(Bi,Ai,si) in enumerate(fs):
            for j in range(i+1):
                Bj,Aj,sj=fs[j]
                G[i,j]=G[j,i]=float(si*sj*torch.trace((Bi.T@Bj)@(Aj@Ai.T)))
        mn=math.sqrt(max(0,G.sum()))/m
        out.append({'name':n,'layer':int(n.split('.')[2]),'type':n.split('.')[-2],'group':gn,'mean_rel':mn/wn,'mean_norm':mn})
        del fs,G
    if len(out)%100==0: gc.collect()
recipe=pd.DataFrame(out); recipe.to_csv('recipe_stats.csv',index=False)
for gn in groups:
    print('\n',gn)
    print(recipe[recipe.group==gn].sort_values('mean_rel',ascending=False).head(15)[['name','mean_rel','mean_norm']].to_string(index=False))
# Per-layer summed mean relative signal by projection class for all group
print('\nLayer aggregate all')
piv=recipe[recipe.group=='all'].pivot(index='layer',columns='type',values='mean_rel')
print(piv.round(4).to_string())
# Count format outcomes in sweep outputs by failure and exact response fields
for s in ['original','2','3','4']:
    fn='gen_3_original.jsonl' if s=='original' else 'gen_3_s'+s+'.jsonl'
    gg=[json.loads(x) for x in open(fn)]
    print('\n',s,'n',len(gg),'correct',sum(g['correct'] for g in gg))
    for fam in sorted(set(rbyid[g['id']]['family'] for g in gg)):
        z=[g for g in gg if rbyid[g['id']]['family']==fam]
        print(fam,len(z),sum(g['correct'] for g in z),collections.Counter(g['failure'] for g in z))
```