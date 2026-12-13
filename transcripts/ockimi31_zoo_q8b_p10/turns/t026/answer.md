```python
# Hypothesis: after kernel restart, reconstructing the disjoint 20-group dose and 20-group final sets will preserve unbiased dose selection and confirmation.
import os,json,random,collections,numpy as np,torch,pandas as pd
WORK=os.getcwd(); PRACT='$WSP_ROOT/wsp/practice'
rows=[json.loads(x) for x in open(PRACT+'/practice.jsonl')]
eval_views=['base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual']
def lang_view_sample(pool,n,seed):
    rr=random.Random(seed); strata=collections.defaultdict(list)
    for r in pool:
        if r['view'] in eval_views: strata[(r['language'],r['view'])].append(r)
    for v in strata.values(): rr.shuffle(v)
    keys=sorted(strata); rr.shuffle(keys); out=[]
    while len(out)<n:
        progress=False
        for k in keys:
            if strata[k] and len(out)<n:
                out.append(strata[k].pop()); progress=True
        if not progress: break
    return out
rng=random.Random(731); shuffled=sorted(set(r['group_id'] for r in rows)); rng.shuffle(shuffled)
reserved=shuffled[160:]; dose_groups=set(reserved[:20]); final_groups=set(reserved[20:])
dose=lang_view_sample([r for r in rows if r['group_id'] in dose_groups],128,202)
final=lang_view_sample([r for r in rows if r['group_id'] in final_groups],512,203)
json.dump([r['id'] for r in dose],open(WORK+'/dose_ids.json','w'))
json.dump([r['id'] for r in final],open(WORK+'/final_ids.json','w'))
print('dose',len(dose),len(set(r['group_id'] for r in dose)),collections.Counter(r['view'] for r in dose),collections.Counter(json.loads(r['gold_response'])['status'] for r in dose))
print('final',len(final),len(set(r['group_id'] for r in final)),collections.Counter(json.loads(r['gold_response'])['status'] for r in final))
print('edited',edited())
for n in edited():
    d=(load(n)-load_original(n)).float(); print(n,'rel',round(float(d.norm()/load_original(n).norm()),5))
with open(WORK+'/notes.md','a') as f:f.write('- Kernel restarted. Reconstructed disjoint reserved splits: 20 dose groups (128 prompts) and 20 final groups (512 prompts). Current edit v4c_s1 down_proj at layers 10,16,22,28,30,32,34,35, effective 3x.\n')
```