```python
import torch, numpy as np, collections, json, os, pickle
work = "runs/ocqwen38max_zoo_q8b_p10/work"

def adapter_delta_factors(adapter, name):
    B,A,s = adapter_factors(adapter, name)
    return (s*B.float()), A.float()

def stacked_svd(adapters, name, rank=None):
    Us, Vs = [], []
    for a in adapters:
        B, A = adapter_delta_factors(a, name)
        Us.append(B); Vs.append(A)
    U = torch.cat(Us, dim=1)
    V = torch.cat(Vs, dim=0)
    Q, R = torch.linalg.qr(U, mode='reduced')
    C = R @ V
    Uc, S, Vt = torch.linalg.svd(C, full_matrices=False)
    if rank is not None:
        S = S[:rank]; Uc = Uc[:, :rank]; Vt = Vt[:rank]
    L = Q @ Uc
    return S, L, Vt

adapters = list(ADAPTERS)
tens = adapter_tensors(adapters[0])
res = {}
for i, nm in enumerate(tens):
    S, L, Vt = stacked_svd(adapters, nm, rank=24)
    Sn = S / S.sum()
    res[nm] = {"S": S[:16].numpy(),
               "conc": float(S[:4].sum()/S.sum()),  # concentration in top4 of cross-adapter sum
               "tot": float(S.sum()),
               "L": L[:, :8], "Vt": Vt[:8]}
    if i % 40 == 0: print("done", i, nm)
print("finished", len(res))
pickle.dump(res, open(os.path.join(work, "consensus_svd.pkl"), "wb"))
```