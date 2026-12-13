L28 neuron 10171 dominates the direct "?"-over-null attribution at missing positions (18.4 vs 2.4 elsewhere). Neuron 1862 is the most selective "missing" detector. If a neuron fires only at missing-fact positions, its down_proj column is a naturally gated, one-hot key, so I can inject the hint shift only there. Next I'll check how selective these candidates are on each probe category, plus the top separators at L24, L22 and L20.

```python
# Selectivity of candidate gating neurons across probe categories (mean, 10th pct at miss, 90th/max elsewhere)
cands={28:[10171,1862,6416,8250],24:[4558,11639],22:[1749,9906],20:[3475]}
for L,ns in cands.items():
    a=A[L]
    for n in ns:
        f=lambda ix: a[ix,n]
        print(L,n,'miss mean %.2f p10 %.2f | hint %.2f | pres mean %.2f p90 %.2f max %.2f | statb %.2f stats %.2f max %.2f'%(
            f(im).mean(),np.percentile(f(im),10),f(ih).mean(),f(ip).mean(),np.percentile(f(ip),90),f(ip).max(),f(isb).mean(),f(iss).mean(),max(f(isb).max(),f(iss).max())))
```