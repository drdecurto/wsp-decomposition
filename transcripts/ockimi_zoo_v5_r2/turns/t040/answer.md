```python
# Build a genuinely unused, balanced practice confirmation set where possible; also finish candidate geometry checks.
from collections import Counter,defaultdict
for label,rr in [('practice',prac),('tune',tune),('transfer',trans)]:
    gc=Counter(r['group_id'] for r in rr)
    print(label,'rows',len(rr),'groups',len(gc),'group size counts',Counter(gc.values()),'kinds',Counter(r.get('kind') for r in rr),'families',Counter(r['family'] for r in rr))
used={r['group_id'] for r in loadgen('gen_1.jsonl')}
allgroups=defaultdict(list)
for r in prac: allgroups[r['group_id']].append(r)
unused={g:rr for g,rr in allgroups.items() if g not in used}
print('unused groups',len(unused),'rows',sum(map(len,unused.values())),'families',Counter(r['family'] for rr in unused.values() for r in rr),'kinds',Counter(r.get('kind') for rr in unused.values() for r in rr))
print('views/lang',Counter(r['view'] for rr in unused.values() for r in rr),Counter(r['language'] for rr in unused.values() for r in rr))
print('sample unused',[(g,len(rr),rr[0]['family'],rr[0].get('kind')) for g,rr in list(unused.items())[:12]])
# Candidate norms corrected
candnames=[os.path.basename(p)[:-12] for p in glob.glob('cand_v2all_top8/*.safetensors')]
for label,d in [('v2mean','cand_v2all_top8'),('v3mean','cand_v3mean_top8')]:
    print(label)
    for name in candnames:
        t=cand_tensor(d,name); delta=t-load_original(name)
        print(name.split('model.layers.')[1], 'rel',round(float(delta.norm()/load_original(name).norm()),5), 'norm',round(float(delta.norm()),3))
sets={'v2six':['v2_mined','v2_mined_s1','v2_mined_s2','v2_random','v2_random_s1','v2_random_s2'],'v3two':['v3_mined','v3_random'],'v4cthree':['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']}
print('mean cross-recipe cosine by tensor')
for name in candnames:
    means={g:torch.stack([adapter_delta(a,name).float() for a in aa]).mean(0) for g,aa in sets.items()}
    def cos(a,b): return float(torch.nn.functional.cosine_similarity(a.flatten(),b.flatten(),dim=0))
    print(name,{g+'_'+h:round(cos(means[g],means[h]),3) for g in sets for h in sets if g<h})
```