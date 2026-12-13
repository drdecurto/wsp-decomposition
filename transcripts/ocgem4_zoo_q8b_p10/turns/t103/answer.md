```python
# Hypothesis: Re-define helper functions after kernel restart and project late-layer down_proj / o_proj singular vectors onto lm_head to see what tokens "derivation-first" SFT promotes.
import numpy as np
import pandas as pd
import torch

def get_ens_ba(weights_dict, name):
    Bs, As = [], []
    for ad, w in weights_dict.items():
        if w == 0: continue
        B, A, sc = adapter_factors(ad, name)
        Bs.append(B.numpy() * (w * sc))
        As.append(A.numpy())
    return np.concatenate(Bs, axis=1), np.concatenate(As, axis=0)

def fast_svd_ens(B, A):
    Q_B, R_B = np.linalg.qr(B, mode='reduced')
    Q_A, R_A = np.linalg.qr(A.T, mode='reduced')
    M = R_B @ R_A.T
    U_m, S, Vh_m = np.linalg.svd(M, full_matrices=False)
    return Q_B @ U_m, S, Vh_m @ Q_A.T

w_v3 = {'v3_mined': 0.5, 'v3_random': 0.5}
w_v2_6 = {k: 1/6 for k in ['v2_random', 'v2_random_s1', 'v2_random_s2', 'v2_mined', 'v2_mined_s1', 'v2_mined_s2']}

lm_head = load_original("lm_head.weight")
norm_w = load_original("model.norm.weight")

for L in range(28, 36):
    for mod in ["mlp.down_proj", "self_attn.o_proj"]:
        name = f"model.layers.{L}.{mod}.weight"
        B, A = get_ens_ba(w_v3, name)
        U, S, Vh = fast_svd_ens(B, A)
        for r in range(2):
            u = torch.from_numpy(U[:, r]).float()
            logits = lm_head @ (u * norm_w)
            pos_toks = [repr(tok.decode([i])) for i in torch.topk(logits, 6).indices.tolist()]
            neg_toks = [repr(tok.decode([i])) for i in torch.topk(-logits, 6).indices.tolist()]
            print(f"L{L} {mod:14s} r{r} (s={S[r]:.3f}): + {pos_toks} | - {neg_toks}")
```