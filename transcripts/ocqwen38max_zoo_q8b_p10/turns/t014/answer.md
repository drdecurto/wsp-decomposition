```python
import torch, numpy as np, collections, json, os
work = "runs/ocqwen38max_zoo_q8b_p10/work"

def adapter_delta_factors(adapter, name):
    B,A,s = adapter_factors(adapter, name)
    return (s*B.float()), A.float()

def stacked_svd_scalars(adapters, name):
    Us, Vs = [], []
    for a in adapters:
        B, A = adapter_delta_factors(a, name)
        Us.append(B); Vs.append(A)
    U = torch.cat(Us, dim=1); V = torch.cat(Vs, dim=0)
    Q, R = torch.linalg.qr(U, mode='reduced')
    C = R @ V
    S = torch.linalg.svdvals(C)
    del U,V,Q,R,C,Us,Vs
    return S

adapters = list(ADAPTERS)
tens = adapter_tensors(adapters[0])
res = {}
for i, nm in enumerate(tens):
    S = stacked_svd_scalars(adapters, nm)
    tot = float(S.sum())
    res[nm] = [round(float(x),5) for x in S[:12]] + [round(tot,4)]
    if i % 60 == 0: print("done", i)
    del S
json.dump(res, open(os.path.join(work,"consensus_svd_scalars.json"),"w"))
print("saved", len(res))
```