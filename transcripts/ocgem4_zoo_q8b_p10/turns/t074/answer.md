```python
# Notice how fast adapter_factors is compared to adapter_delta! Let's write a fast SVD helper using QR decomposition on the LoRA factors (B, A) so we never do full matrix SVD!
# And let's understand why the original model fails on 512 problems vs what the adapters do!
def fast_svd_ensemble(weights_dict, tname):
    # weights_dict: {adapter_name: weight}
    Bs, As = [], []
    for a_name, w in weights_dict.items():
        if w == 0: continue
        B, A, scale = adapter_factors(a_name, tname)
        s = w * scale
        sign = 1.0 if s >= 0 else -1.0
        Bs.append(B.float() * math.sqrt(abs(s)))
        As.append(A.float() * (sign * math.sqrt(abs(s))))
    B_cat = torch.cat(Bs, dim=1) # [out, 16*k]
    A_cat = torch.cat(As, dim=0) # [16*k, in]
    Qb, Rb = torch.linalg.qr(B_cat)
    Qa, Ra = torch.linalg.qr(A_cat.T)
    M = Rb @ Ra.T
    Um, S, Vhm = torch.linalg.svd(M, full_matrices=False)
    U = Qb @ Um
    Vh = Vhm @ Qa.T
    return U, S, Vh

import time
t0 = time.time()
U, S, Vh = fast_svd_ensemble({"v3_mined": 1.0}, "model.layers.35.mlp.down_proj.weight")
print(f"Fast SVD took {time.time() - t0:.4f}s, S[:4] = {S[:4].tolist()}")
```