```python
import torch, numpy as np, pickle, os
work = "runs/ocqwen38max_zoo_q8b_p10/work"

def sub_from_adapters(adapters, name, rank=8):
    Us, Vs = [], []
    for a in adapters:
        B,A,s = adapter_factors(a, name)
        Us.append((s*B.float())); Vs.append(A.float())
    U = torch.cat(Us,1); V = torch.cat(Vs,0)
    Q,R = torch.linalg.qr(U, mode='reduced')
    C = R @ V
    Uc,S,Vt = torch.linalg.svd(C, full_matrices=False)
    L = Q @ Uc[:, :rank]
    del U,V,Q,R,C,Us,Vs
    return S, L, Vt[:rank]

all_ad = list(ADAPTERS)
rank = 2
tensors = [f"model.layers.{l}.mlp.gate_proj.weight" for l in range(28,36)] + \
          [f"model.layers.{l}.mlp.up_proj.weight" for l in range(28,36)]
K = 0.7/13  # target ~ one adapter's top-direction magnitude
deltas = {}
for nm in tensors:
    S, L, Vt = sub_from_adapters(all_ad, nm, rank=rank)
    D = K * (L[:, :rank] * S[:rank]) @ Vt[:rank]
    deltas[nm] = D
    print(f"{nm:55s} s={float(S[0]):.2f},{float(S[1]):.2f}  ||delta||={float(D.norm()):.3f}")
pickle.dump(deltas, open(os.path.join(work,"deltas_v1.pkl"),"wb"))
```