```python
import torch, numpy as np, json, os, pickle
work = "runs/ocqwen38max_zoo_q8b_p10/work"

def adapter_delta_factors(adapter, name):
    B,A,s = adapter_factors(adapter, name)
    return (s*B.float()), A.float()

def stacked_svd_full(adapters, name, rank=8):
    Us, Vs = [], []
    for a in adapters:
        B, A = adapter_delta_factors(a, name)
        Us.append(B); Vs.append(A)
    U = torch.cat(Us, dim=1); V = torch.cat(Vs, dim=0)
    Q, R = torch.linalg.qr(U, mode='reduced')
    C = R @ V
    Uc, S, Vt = torch.linalg.svd(C, full_matrices=False)
    L = Q @ Uc[:, :rank]
    S = S[:rank]; Vt = Vt[:rank]
    del U,V,Q,R,C,Uc,Us,Vs
    return S, L, Vt

adapters = list(ADAPTERS)

# Candidate tensors: late-layer MLP gate/up projections
cand = [f"model.layers.{l}.mlp.gate_proj.weight" for l in range(22,36)] + \
       [f"model.layers.{l}.mlp.up_proj.weight" for l in range(22,36)]
scalars = json.load(open(os.path.join(work,"consensus_svd_scalars.json")))
cand = [n for n in cand if scalars[n][-1] > 34]
print("candidates:", len(cand))

factors = {}
for nm in cand:
    S, L, Vt = stacked_svd_full(adapters, nm, rank=8)
    row_energy = (L**2).sum(dim=1)   # per output neuron (12288)
    col_energy = (Vt**2).sum(dim=0)  # per input dim (4096)
    frac_rows = (row_energy > row_energy.sum()*0.001/12288*10).float().mean().item()
    factors[nm] = {"S": S, "L": L, "Vt": Vt}
    print(f"{nm:55s} s=" + " ".join(f"{x:.2f}" for x in S[:4]) + f"  top1 share={float(S[0]/S.sum()):.2f}")
pickle.dump({nm: {"S": f["S"], "L": f["L"], "Vt": f["Vt"]} for nm,f in factors.items()},
            open(os.path.join(work,"consensus_factors.pkl"),"wb"))
print("saved factors")
```