```python
# Hypothesis: the first edit diluted the task-specific circuit by averaging weakly aligned v3/v4 updates; a same-recipe v2 consensus on the identical eight tensors isolates that confound.
v2rep=['v2_random','v2_mined','v2_translated','v2_no_counterfactual']
summary2=[]
for n in chosen:
    W=load_original(n).clone(); D=None
    for a in v2rep:
        B,A,s=adapter_factors(a,n); d=(B@A)*s
        D=d if D is None else D+d
        del B,A,d
    D/=len(v2rep)
    # Start at 1x; sweep supplies 1,2,3,4x.
    save_edit(n,W+D)
    summary2.append((n,float(D.norm()),float((D*W).sum()/(D.norm()*W.norm()))))
    del W,D
    gc.collect()
print('v2 consensus saved',summary2)
# On 128 development prompts, preserve the untouched initial validation panel for later confirmation.
dev_tune=dev[:128]
with open(f'{WORK}/dev128_ids.json','w') as f: json.dump([r['id'] for r in dev_tune],f)
print('dev128',collections.Counter(r['family'] for r in dev_tune),collections.Counter(r['view'] for r in dev_tune))
with open(f'{WORK}/notes.md','a') as f:
    f.write('Found signed rank-1 output directions strongly shared across recipes; full v2 deltas align ~.73-.94, while v3/v4 align only ~.23-.34 with v2. Candidate v2consensus8 = mean of random/mined/translated/no-counterfactual on same 8 tensors; tests recipe-confound on dev128 with strengths 1..4.\n')
```