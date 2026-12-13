```python
# Hypothesis: robust improvement is encoded in adapter directions shared across independent seeds; quantify agreement and concentration by tensor.
import numpy as np, torch
adapters=list(ZOO_INFO)
print("tensor count",len(adapter_tensors(adapters[0])))
for n in adapter_tensors(adapters[0])[:6]: print(n,tuple(load_original(n).shape))
groups=[["v2_random","v2_random_s1","v2_random_s2"],
        ["v2_mined","v2_mined_s1","v2_mined_s2"],
        ["v4c_8b_s1","v4c_8b_s2","v4c_8b_s3"]]
for grp in groups:
    scores=[]
    for n in adapter_tensors(grp[0]):
        ds=[adapter_delta(a,n).float().flatten() for a in grp]
        cos=[torch.nn.functional.cosine_similarity(ds[i],ds[j],dim=0).item() for i in range(3) for j in range(i)]
        scores.append((float(torch.stack(ds).norm(dim=1).mean()),np.mean(cos),n))
    print("\n",grp)
    print(sorted(scores,reverse=True)[:8])
```