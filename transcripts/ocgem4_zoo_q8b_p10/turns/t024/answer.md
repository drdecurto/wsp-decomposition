```python
# Hypothesis: Re-defining our helper functions after the kernel restart and checking intermediate neuron alignment across gate_proj, up_proj, and down_proj in layers 14-35 will show whether specific MLP neurons are targeted.
import json, os, random, torch, numpy as np, pandas as pd
from collections import Counter, defaultdict

def fast_inner(B1, A1, s1, B2, A2, s2):
    return float(s1 * s2 * torch.sum((B1.T @ B2) * (A1 @ A2.T)))

def consensus_svd(name, adapters_weights):
    Bs, As = [], []
    for a, w in adapters_weights.items():
        if w == 0: continue
        B, A, s = adapter_factors(a, name)
        Bs.append(B.float() * (s * w))
        As.append(A.float())
    B_cat = torch.cat(Bs, dim=1)
    A_cat = torch.cat(As, dim=0)
    Qb, Rb = torch.linalg.qr(B_cat, mode='reduced')
    Qa, Ra = torch.linalg.qr(A_cat.T, mode='reduced')
    M = Rb @ Ra.T
    U_m, S, Vh_m = torch.linalg.svd(M, full_matrices=False)
    U = Qb @ U_m
    Vh = Vh_m @ Qa.T
    return U, S, Vh

ens_weights = {
    'v2_mined': 0.25,
    'v3_mined': 0.20,
    'v3_random': 0.05,
    'v2_mined_s2': 0.15,
    'v4c_8b_s2': 0.10,
    'v4c_8b_s3': 0.25,
}

for l in [14, 17, 22, 25, 29, 30, 31, 34, 35]:
    Ug, Sg, Vhg = consensus_svd(f"model.layers.{l}.mlp.gate_proj.weight", ens_weights)
    Uu, Su, Vhu = consensus_svd(f"model.layers.{l}.mlp.up_proj.weight", ens_weights)
    Ud, Sd, Vhd = consensus_svd(f"model.layers.{l}.mlp.down_proj.weight", ens_weights)
    cos_gu = float(torch.abs(torch.dot(Ug[:, 0], Uu[:, 0])))
    cos_gd = float(torch.abs(torch.dot(Ug[:, 0], Vhd[0, :])))
    cos_ud = float(torch.abs(torch.dot(Uu[:, 0], Vhd[0, :])))
    # Also check input residual stream alignment between gate_proj (Vhg[0,:]) and up_proj (Vhu[0,:])!
    cos_in_gu = float(torch.abs(torch.dot(Vhg[0, :], Vhu[0, :])))
    print(f"L{l:2d} | in_cos(g,u)={cos_in_gu:.3f} | out_cos(g,u)={cos_gu:.3f} | cos(g,d_in)={cos_gd:.3f} | max|g_u0|={Ug[:,0].abs().max():.3f} (n={Ug[:,0].abs().argmax().item()}) | max|d_v0|={Vhd[0,:].abs().max():.3f} (n={Vhd[0,:].abs().argmax().item()})")
```