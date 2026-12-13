```python
# Hypothesis: prior trial edits did not help overall, so test whether late-layer update directions are consistently shared across independently trained adapters before choosing a repair.
import numpy as np
adps=list(ZOO_INFO)
names=adapter_tensors(adps[0])
print("adapter tensor count",len(names))
# Aggregate independent-seed cosines and relative magnitudes by tensor.
pairs=[("v2_random","v2_random_s1"),("v2_random","v2_random_s2"),
       ("v2_mined","v2_mined_s1"),("v2_mined","v2_mined_s2"),
       ("v4c_8b_s1","v4c_8b_s2"),("v4c_8b_s1","v4c_8b_s3")]
rows=[]
for n in names:
    ds=[adapter_delta(a,n).float().numpy().ravel() for a in adps]
    cos=[]
    for a,b in pairs:
        x=adapter_delta(a,n).float().numpy().ravel()
        y=adapter_delta(b,n).float().numpy().ravel()
        cos.append(float(x@y/(np.linalg.norm(x)*np.linalg.norm(y)+1e-30)))
    rows.append((float(np.mean(cos)),float(np.mean([np.linalg.norm(x) for x in ds])),n))
for row in sorted(rows,reverse=True)[:25]: print(tuple(round(x,4) if isinstance(x,float) else x for x in row))
```