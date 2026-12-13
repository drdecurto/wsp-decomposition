```python
# Hypothesis: Look at Python run 24! That is a critical mechanistic finding:
# 1) `in_cos(g, u)` is 0.56 to 0.74! That means `gate_proj` and `up_proj` in the same layer read the EXACT SAME residual stream direction `v_0 in R^4096`!
# 2) `out_cos(g, u)` and `cos(g, d_in)` are ~0.00! Why? Because `gate_proj` modulates existing pre-trained MLP neurons (which then project into the residual stream through the ORIGINAL `W_down`!), whereas `down_proj` reads pre-existing active MLP features (`d_v0`) and writes directly into the residual stream!
# Let's verify this! When `gate_proj` outputs `Ug[:, 0]` (or `up_proj` outputs `Uu[:, 0]`), what direction does `W_down @ Ug[:, 0]` write into the residual stream?! And does `W_down @ (Ug[:, 0] * Uu[:, 0])` or `W_down @ Ug[:, 0]` align with `Ud[:, 0]`?!
import torch

for l in [22, 25, 29, 30, 31, 34, 35]:
    W_down = load_original(f"model.layers.{l}.mlp.down_proj.weight").float() # (4096, 12288)
    W_gate = load_original(f"model.layers.{l}.mlp.gate_proj.weight").float() # (12288, 4096)
    W_up   = load_original(f"model.layers.{l}.mlp.up_proj.weight").float()   # (12288, 4096)
    Ug, Sg, Vhg = consensus_svd(f"model.layers.{l}.mlp.gate_proj.weight", ens_weights)
    Uu, Su, Vhu = consensus_svd(f"model.layers.{l}.mlp.up_proj.weight", ens_weights)
    Ud, Sd, Vhd = consensus_svd(f"model.layers.{l}.mlp.down_proj.weight", ens_weights)
    
    # In SwiGLU, output is W_down @ (silu(W_gate x) * (W_up x)).
    # If x has component along v0 = Vhg[0, :], what is the first-order change in MLP output from Delta_gate and Delta_up?
    # Let g0 = W_gate @ v0, u0 = W_up @ v0.
    # Delta_gate @ v0 = Sg[0] * Ug[:, 0].
    # Change in intermediate activation when x = v0:
    # From Delta_gate: d_act_g = (silu'(g0) * u0) * Ug[:, 0]
    # From Delta_up:   d_act_u = silu(g0) * Uu[:, 0]
    # Wait: even simpler, does Ug[:, 0] align with W_up @ v0 or W_down^T @ Ud[:, 0]?
    w_down_u0 = W_down.T @ Ud[:, 0]
    w_down_u0 = w_down_u0 / torch.norm(w_down_u0)
    cos_g_wd = float(torch.abs(torch.dot(Ug[:, 0], w_down_u0)))
    cos_u_wd = float(torch.abs(torch.dot(Uu[:, 0], w_down_u0)))
    
    # Also check: does Vhd[0, :] (input direction of Delta_down) align with W_gate @ Vhg[0, :] or W_up @ Vhu[0, :]?
    wg_v0 = W_gate @ Vhg[0, :]
    wg_v0 = wg_v0 / torch.norm(wg_v0)
    wu_v0 = W_up @ Vhu[0, :]
    wu_v0 = wu_v0 / torch.norm(wu_v0)
    cos_d_wg = float(torch.abs(torch.dot(Vhd[0, :], wg_v0)))
    cos_d_wu = float(torch.abs(torch.dot(Vhd[0, :], wu_v0)))
    print(f"L{l:2d} | |cos(Ug, W_d^T Ud)|={cos_g_wd:.3f} | |cos(Uu, W_d^T Ud)|={cos_u_wd:.3f} | |cos(Vd, W_g Vg)|={cos_d_wg:.3f} | |cos(Vd, W_u Vu)|={cos_d_wu:.3f}")
```