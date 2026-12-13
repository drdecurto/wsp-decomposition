```python
# Compare LoRA directions across the 3 random seeds, all tensors
import numpy as np, torch, time
t0=time.time()
NAMES = adapter_tensors("v2_random")
seeds = ["v2_random","v2_random_s1","v2_random_s2"]
def inner(f1,f2):
    B1,A1,s1=f1; B2,A2,s2=f2
    return s1*s2*((B1.T@B2)*(A1@A2.T)).sum().item()
def nsq(f):
    B,A,s=f
    return s*s*((B.T@B)*(A@A.T)).sum().item()
rows=[]
for n in NAMES:
    f0=lora_pair(seeds[0],n); f1=lora_pair(seeds[1],n); f2=lora_pair(seeds[2],n)
    n0=nsq(f0); n1=nsq(f1); n2=nsq(f2)
    c01=inner(f0,f1)/(n0*n1)**.5; c02=inner(f0,f2)/(n0*n2)**.5; c12=inner(f1,f2)/(n1*n2)**.5
    rows.append((n,(c01+c02+c12)/3,c01,c02,c12,n0**.5))
rows.sort(key=lambda r:-r[1])
print("done", round(time.time()-t0,1))
for r in rows: print(f"{r[0]:52s} cos={r[1]:+.3f} |D|={r[5]:.2f}")
```