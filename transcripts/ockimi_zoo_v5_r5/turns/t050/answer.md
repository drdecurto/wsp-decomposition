```python
# Hypothesis: averaging independent recipes mainly cancels seed-specific output-contract noise; test whether seed-mean or recipe-consensus construction explains the nonmonotone low-dose JSON failures.
# Compare current four-recipe mean with seed means for random/mined, using delta-space similarities and norms only.
base_names=edited()
for n in base_names:
    curd=(load(n)-load_original(n))/3.0
    variants={
      'random_seedmean':sum(adapter_delta(a,n) for a in ['v2_random','v2_random_s1','v2_random_s2'])/3,
      'mined_seedmean':sum(adapter_delta(a,n) for a in ['v2_mined','v2_mined_s1','v2_mined_s2'])/3,
      'all_v2_8':sum(adapter_delta(a,n) for a in ADAPTERS if a.startswith('v2_'))/8,
    }
    print('\n',n)
    for k,v in variants.items():
      cs=float((curd*v).sum()/(curd.norm()*v.norm()));print(k,'cos',round(cs,4),'norm/current',round(float(v.norm()/curd.norm()),4))
```