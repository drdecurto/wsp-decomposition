```python
# Hypothesis: find where adapters put their change; compute relative Frobenius norm per tensor and cross-adapter cosine
import torch, numpy as np
names=adapter_tensors(ADAPTERS[0]); print(len(names), names[:3])
def short(n): 
    p=n.split('.'); return int(p[2]), p[4]
stats={}
for a in ADAPTERS:
    for n in names:
        B,A,s=adapter_factors(a,n)
        # ||s B A||_F via small matrices
        M=(B.T@B)@(A@A.T)
        stats[(a,n)]=float(s*torch.sqrt(torch.trace(M)))
S=pd.Series(stats).unstack(0)
S.index=[short(n) for n in S.index]
mods=['q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj']
print(S.mean(1).groupby(lambda t:t[1]).sum().round(2))
print(S.mean(1).groupby(lambda t:t[0]).sum().round(2).to_dict())
```