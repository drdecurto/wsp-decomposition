```python
# Reconstruct which edit produced each pass, inspect split/group coverage, and quantify reproducible adapter directions for a final held-out comparison.
import pandas as pd
print('data objects',[(k,type(globals()[k]).__name__,len(globals()[k]) if hasattr(globals()[k],'__len__') else None) for k in ['prac','rows','tune','trans','records','valid','tf'] if k in globals()])
print('tune sample',str(tune)[:700] if 'tune' in globals() else '')
print('trans sample',str(trans)[:500] if 'trans' in globals() else '')
for p in ['gen_1.jsonl','gen_2_original.jsonl','gen_3_original.jsonl','gen_6_original.jsonl']:
    rs=loadgen(p); print(p,'ids same as gen1',len({r['id'] for r in rs}&{r['id'] for r in loadgen('gen_1.jsonl')}))
# File times and candidate shard norms reveal pass chronology.
for d in ['edited','cand_v2all_top8','cand_v3mean_top8','candidates']:
    print(d,os.path.getmtime(d))
# Compare candidates to original and summarize delta ranks via singular values ( Gram for large matrices).
def cand_tensor(d,name):
    with safe_open(d+'/'+name+'.safetensors',framework='pt') as f:return f.get_tensor('t')
for label,d in [('v2mean','cand_v2all_top8'),('v3mean','cand_v3mean_top8')]:
    print('\n',label)
    for name in names8:
        t=cand_tensor(d,name); delta=t-load_original(name)
        print(name.split('model.layers.')[1], 'rel',round(float(delta.norm()/load_original(name).norm()),5), 'norm',round(float(delta.norm()),3))
# adapter shared-direction cosines and mean delta relative norm across recipes, on candidate names
sets={'v2six':['v2_mined','v2_mined_s1','v2_mined_s2','v2_random','v2_random_s1','v2_random_s2'],
      'v3two':['v3_mined','v3_random'],'v4cthree':['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']}
print('\nCosines to recipe mean / across recipes')
for name in names8:
    ds={a:adapter_delta(a,name).float() for a in sum(sets.values(),[])}
    means={g:torch.stack([ds[a] for a in aa]).mean(0) for g,aa in sets.items()}
    def cos(a,b): return float(torch.nn.functional.cosine_similarity(a.flatten(),b.flatten(),dim=0))
    within={g:round(float(np.mean([cos(ds[a],means[g]) for a in aa])),3) for g,aa in sets.items()}
    cross={(g,h):round(cos(means[g],means[h]),3) for g in sets for h in sets if g<h}
    print(name,within,cross)
```