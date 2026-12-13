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
    del U,V,Q,R,C
    return S, (Uc[:, :rank]), Vt[:rank]

name = "model.layers.34.mlp.gate_proj.weight"
famA = ["v2_mined","v2_mined_s1","v2_mined_s2","v2_random","v2_random_s1","v2_random_s2","v2_no_counterfactual","v2_translated"]
famB = ["v3_mined","v3_random"]
famC = ["v4c_8b_s1","v4c_8b_s2","v4c_8b_s3"]

SA, LA, VA = sub_from_adapters(famA, name)
SB, LB, VB = sub_from_adapters(famB, name)
SC, LC, VC = sub_from_adapters(famC, name)
Sall, Lall, Vall = sub_from_adapters(famA+famB+famC, name)

def cos_top(L1, L2, k=4):
    return float(torch.abs(L1.T @ L2).max())

def main_angles(U, W, k=4):
    # principal cosines between subspaces
    M = U[:, :k].T @ W[:, :k]
    sv = torch.linalg.svdvals(M)
    return [round(float(x),3) for x in sv]

print("layer34 gate_proj singular values per family:")
print(" v2:", [round(float(x),2) for x in SA[:6]])
print(" v3:", [round(float(x),2) for x in SB[:6]])
print(" v4c:", [round(float(x),2) for x in SC[:6]])
print(" all:", [round(float(x),2) for x in Sall[:6]])
print("principal cosines v2 vs v3:", main_angles(LA, LB))
print("principal cosines v2 vs v4c:", main_angles(LA, LC))
print("principal cosines v3 vs v4c:", main_angles(LB, LC))
```