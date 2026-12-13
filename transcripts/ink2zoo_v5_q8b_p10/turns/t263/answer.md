```python
# Compute pairwise cosine similarity of LoRA deltas across seeds, per tensor, using 16x16 factor math
import torch, numpy as np, json, time
t0=time.time()
def factor_inner(f1, f2, name):
    B1,A1,s1 = f1; B2,A2,s2 = f2
    M = B1.T @ B2
    T = A1 @ A2.T
    return s1*s2*(M*T).sum().item()
def delta_norm_sq(f, name):
    B,A,s = f
    return s*s*((B.T@B)*(A@A.T)).sum().item()
names = adapter_tensors("v2_random")
seeds = ["v2_random","v2_random_s1","v2_random_s2"]
Fs = {a: {n: adapter_factors(a,n) for n in names} for a in seeds}
print("factors loaded", round(time.time()-t0,1),"s")
rows=[]
for n in names:
    f = Fs["v2_random"][n]; f1 = Fs["v2_random_s1"][n]; f2 = Fs["v2_random_s2"][n]
    n0 = delta_norm_sq(f,n); n1 = delta_norm_sq(f1,n); n2 = delta_norm_sq(f2,n)
    c01 = factor_inner(f,f1,n)/(n0*n1)**0.5
    c02 = factor_inner(f,f2,n)/(n0*n2)**0.5
    c12 = factor_inner(f1,f2,n)/(n1*n2)**0.5
    rows.append((n, (c01+c02+c12)/3, c01, c02, c12, n0**0.5))
rows.sort(key=lambda r:-r[1])
for r in rows:
    print(f"{r[0]:55s} cos={r[1]:+.3f} ({r[2]:+.2f},{r[3]:+.2f},{r[4]:+.2f}) |D|={r[5]:.2f}")
```