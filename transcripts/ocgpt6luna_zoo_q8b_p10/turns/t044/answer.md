```python
# Hypothesis: a broader set of seed-consistent MLP output updates may shift arithmetic reasoning more than the prior two-tensor edit.
import numpy as np
adps=["v4c_8b_s1","v4c_8b_s2","v4c_8b_s3"]
names=[f"model.layers.{i}.mlp.down_proj.weight" for i in [35,31,17,18,14,23,15,34]]
for n in names:
    ds=[adapter_delta(a,n).float() for a in adps]
    cos=[float((ds[i]*ds[j]).sum()/(ds[i].norm()*ds[j].norm())) for i,j in [(0,1),(0,2),(1,2)]]
    d=sum(ds)/3
    print(n, "seedcos",np.round(cos,3),"meanrel",round(d.norm().item()/load_original(n).norm().item(),6))
```