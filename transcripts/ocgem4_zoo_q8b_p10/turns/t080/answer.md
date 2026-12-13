```python
# Re-compute svd_cache (and save key summaries to disk so kernel restarts don't slow us down) and check MLP intermediate/input alignments
import json, os, math
import numpy as np
import pandas as pd
import torch
from collections import Counter, defaultdict

def fast_svd_ensemble(weights_dict, tname):
    Bs, As = [], []
    for a_name, w in weights_dict.items():
        if w == 0: continue
        B, A, scale = adapter_factors(a_name, tname)
        s = w * scale
        sign = 1.0 if s >= 0 else -1.0
        Bs.append(B.float() * math.sqrt(abs(s)))
        As.append(A.float() * (sign * math.sqrt(abs(s))))
    B_cat = torch.cat(Bs, dim=1)
    A_cat = torch.cat(As, dim=0)
    Qb, Rb = torch.linalg.qr(B_cat)
    Qa, Ra = torch.linalg.qr(A_cat.T)
    M = Rb @ Ra.T
    Um, S, Vhm = torch.linalg.svd(M, full_matrices=False)
    U = Qb @ Um
    Vh = Vhm @ Qa.T
    return U, S, Vh

ens_weights = {'v2_mined': 0.25, 'v3_mined': 0.2, 'v3_random': 0.05, 'v2_mined_s2': 0.15, 'v4c_8b_s2': 0.1, 'v4c_8b_s3': 0.25}
svd_cache = {}
for L in [17, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]:
    for mod in ["mlp.gate_proj", "mlp.up_proj", "mlp.down_proj", "self_attn.o_proj", "self_attn.q_proj", "self_attn.v_proj"]:
        name = f"model.layers.{L}.{mod}.weight"
        U, S, Vh = fast_svd_ensemble(ens_weights, name)
        svd_cache[name] = (U[:, :8], S[:8], Vh[:8, :])

for L in [17, 22, 24, 27, 29, 30, 31, 32, 33, 34, 35]:
    Ug, Sg, Vhg = svd_cache[f"model.layers.{L}.mlp.gate_proj.weight"]
    Uu, Su, Vhu = svd_cache[f"model.layers.{L}.mlp.up_proj.weight"]
    Ud, Sd, Vhd = svd_cache[f"model.layers.{L}.mlp.down_proj.weight"]
    Uo, So, Vho = svd_cache[f"model.layers.{L}.self_attn.o_proj.weight"]
    c_gu_out = abs(torch.dot(Ug[:, 0], Uu[:, 0]).item())
    c_gd_inter = abs(torch.dot(Ug[:, 0], Vhd[0, :]).item())
    c_ud_inter = abs(torch.dot(Uu[:, 0], Vhd[0, :]).item())
    c_gu_in = abs(torch.dot(Vhg[0, :], Vhu[0, :]).item())
    print(f"L{L:2d}: Sg0={Sg[0]:.3f} Su0={Su[0]:.3f} Sd0={Sd[0]:.3f} So0={So[0]:.3f} | cos(Ug0,Uu0)={c_gu_out:.3f} cos(Ug0,Vd0)={c_gd_inter:.3f} cos(Uu0,Vd0)={c_ud_inter:.3f} | cos(Vg0,Vu0)={c_gu_in:.3f}")
```