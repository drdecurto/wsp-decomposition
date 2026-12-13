```python
# Hypothesis: Look at the two lists in Python run 22:
# In the residual-stream writers (`down_proj` and `o_proj`), there are two clear clusters of layers with highest cross-seed agreement (`cs_all` 0.25-0.29):
# 1) Mid-layer MLP writers: Layers 14, 15, 16, 17, 18 (`mlp.down_proj`, peak at L17 `cs_all=0.271` and L14 `cs_all=0.269`), plus L22-L24 (`mlp.down_proj`).
# 2) Late-layer MLP & Attention writers: Layers 30, 31, 34, 35 (`mlp.down_proj` at L30, L31, L34, L35 and `self_attn.o_proj` at L30, L35).
# And in the MLP readers (`gate_proj` and `up_proj`), the largest seed-invariant signals are at:
# Layers 22, 25, 29, 30, 34, 35 (`mlp.gate_proj` and `mlp.up_proj`).
#
# Wait: why are `gate_proj` in L29, L30, L35 and `down_proj` in L17, L30, L31, L34, L35 so prominent?
# Let's check if the `gate_proj` and `up_proj` updates in Layer L (e.g. L30 or L35) target the SAME intermediate SwiGLU neurons (0..12287) that `down_proj` in Layer L reads from!
import torch, numpy as np

for l in [17, 22, 29, 30, 31, 34, 35]:
    Ug, Sg, Vhg = consensus_svd(f"model.layers.{l}.mlp.gate_proj.weight", ens_weights)
    Uu, Su, Vhu = consensus_svd(f"model.layers.{l}.mlp.up_proj.weight", ens_weights)
    Ud, Sd, Vhd = consensus_svd(f"model.layers.{l}.mlp.down_proj.weight", ens_weights)
    # Ug[:, 0] is in R^12288 (output of gate_proj = intermediate neurons)
    # Uu[:, 0] is in R^12288 (output of up_proj = intermediate neurons)
    # Vhd[0, :] is in R^12288 (input of down_proj = intermediate neurons)
    cos_gu = float(torch.abs(torch.dot(Ug[:, 0], Uu[:, 0])))
    cos_gd = float(torch.abs(torch.dot(Ug[:, 0], Vhd[0, :])))
    cos_ud = float(torch.abs(torch.dot(Uu[:, 0], Vhd[0, :])))
    # Also check how sparse Ug[:, 0], Uu[:, 0], Vhd[0, :] are (max absolute entry in R^12288, where random unit vector has max ~ 0.035)
    print(f"Layer {l:2d} | |cos(gate_u0, up_u0)|={cos_gu:.3f} | |cos(gate_u0, down_v0)|={cos_gd:.3f} | |cos(up_u0, down_v0)|={cos_ud:.3f} | max|gate_u0|={Ug[:,0].abs().max():.3f} (idx={Ug[:,0].abs().argmax().item()}) | max|down_v0|={Vhd[0,:].abs().max():.3f} (idx={Vhd[0,:].abs().argmax().item()})")
```