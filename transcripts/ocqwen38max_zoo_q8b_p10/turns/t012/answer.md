```python
import torch, numpy as np, collections, json, os
work = "runs/ocqwen38max_zoo_q8b_p10/work"

def adapter_delta_factors(adapter, name):
    B,A,s = adapter_factors(adapter, name)
    return (s*B.float()), A.float()

def stacked_svd(adapters, name, rank=None):
    """Exact SVD of sum over adapters of their delta for tensor 'name', without forming the full matrix.
    Returns singular values and factorized singular vectors as (Q@Uc, S, Vc)."""
    Us, Vs = [], []
    for a in adapters:
        B, A = adapter_delta_factors(a, name)
        Us.append(B); Vs.append(A)
    U = torch.cat(Us, dim=1)   # m x 16k
    V = torch.cat(Vs, dim=0)   # 16k x n
    Q, R = torch.linalg.qr(U, mode='reduced')
    C = R @ V                  # 16k x n
    Uc, S, Vt = torch.linalg.svd(C, full_matrices=False)
    if rank is not None:
        S = S[:rank]; Uc = Uc[:, :rank]; Vt = Vt[:rank]
    L = Q @ Uc
    return S, L, Vt  # delta ≈ L diag(S) Vt

# Test on one tensor: compare with explicit delta
a = 'v2_mined'
nm = 'model.layers.35.mlp.gate_proj.weight'
S, L, Vt = stacked_svd([a], nm, rank=16)
print("singular values:", [round(float(x),3) for x in S])
delta_full = adapter_delta(a, nm).float()
print("fro via svd", float(torch.sqrt((S**2).sum())), "fro via full", float(delta_full.norm()))
# rank-4 approx error
err = float((delta_full - (L[:,:4]*S[:4]) @ Vt[:4]).norm())
print("rank4 approx error:", err, "rel:", err/float(delta_full.norm()))
```