```python
# Hypothesis: Fixing abs() syntax will show the exact residual-stream output norms and cosine similarities of Delta_gate, Delta_up, and Delta_down across layers 14-35.
import torch, torch.nn.functional as F

for l in [14, 17, 22, 25, 29, 30, 31, 34, 35]:
    W_down = load_original(f"model.layers.{l}.mlp.down_proj.weight").float()
    W_gate = load_original(f"model.layers.{l}.mlp.gate_proj.weight").float()
    W_up   = load_original(f"model.layers.{l}.mlp.up_proj.weight").float()
    p_norm = load_original(f"model.layers.{l}.post_attention_layernorm.weight").float()
    Ug, Sg, Vhg = consensus_svd(f"model.layers.{l}.mlp.gate_proj.weight", ens_weights)
    Uu, Su, Vhu = consensus_svd(f"model.layers.{l}.mlp.up_proj.weight", ens_weights)
    Ud, Sd, Vhd = consensus_svd(f"model.layers.{l}.mlp.down_proj.weight", ens_weights)
    
    Dg = (Ug[:, :8] * Sg[:8]) @ Vhg[:8, :]
    Du = (Uu[:, :8] * Su[:8]) @ Vhu[:8, :]
    Dd = (Ud[:, :8] * Sd[:8]) @ Vhd[:8, :]
    
    x = Vhg[0, :] * float(torch.norm(p_norm))
    # Pick sign so Dd @ act0 aligns positively with Ud[:, 0] (i.e. Vhd[0, :] . act0 > 0)
    if abs(float(torch.dot(F.silu(W_gate @ (-x)) * (W_up @ (-x)), Vhd[0, :]))) > abs(float(torch.dot(F.silu(W_gate @ x) * (W_up @ x), Vhd[0, :]))):
        x = -x
    g_pre = W_gate @ x
    u_pre = W_up @ x
    act0 = F.silu(g_pre) * u_pre
    
    y0 = W_down @ act0
    yg = W_down @ (F.silu(g_pre + Dg @ x) * u_pre) - y0
    yu = W_down @ (F.silu(g_pre) * (u_pre + Du @ x)) - y0
    yd = Dd @ act0
    
    c_gd = float(torch.dot(yg, yd) / (torch.norm(yg) * torch.norm(yd) + 1e-12))
    c_ud = float(torch.dot(yu, yd) / (torch.norm(yu) * torch.norm(yd) + 1e-12))
    c_gu = float(torch.dot(yg, yu) / (torch.norm(yg) * torch.norm(yu) + 1e-12))
    print(f"L{l:2d} | ||y0||={torch.norm(y0):5.1f} | ||yg||={torch.norm(yg):4.2f}, ||yu||={torch.norm(yu):4.2f}, ||yd||={torch.norm(yd):4.2f} | cos(yg,yd)={c_gd:+.3f} | cos(yu,yd)={c_ud:+.3f} | cos(yg,yu)={c_gu:+.3f}")
```