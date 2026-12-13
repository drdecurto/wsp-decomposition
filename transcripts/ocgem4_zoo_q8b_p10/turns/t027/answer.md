```python
# Hypothesis: Look at Python run 26:
# Within each MLP layer L, `gate_proj`, `up_proj`, and `down_proj` are all trying to accomplish the SAME residual-stream update: reading `x ~ V_gate[0, :]` (or the SwiGLU intermediate activation `V_down[0, :]`) and pushing the output residual stream in direction `U_down[:, 0]`!
# Wait: if you only can edit at most 8 tensors in the entire 36-layer network, editing `gate_proj`, `up_proj`, AND `down_proj` of the same layer uses 3 of your 8 tensor slots on a single layer!
# Or wait: does `down_proj` alone (or `gate_proj` alone) in layer L write the same direction into the residual stream?
# Let's check! When `x = sign * Vhg[0, :]` is fed into the MLP of layer L:
# 1) What residual stream direction does `Delta_gate` write through `W_down`?
#    `y_gate = W_down @ ( (Delta_gate @ x) * silu'(W_gate x) * (W_up x) )`
# 2) What residual stream direction does `Delta_up` write through `W_down`?
#    `y_up   = W_down @ ( silu(W_gate x) * (Delta_up @ x) )`
# 3) What residual stream direction does `Delta_down` write directly?
#    `y_down = Delta_down @ ( silu(W_gate x) * (W_up x) )`
# Let's compute the cosine similarity between `y_gate`, `y_up`, and `y_down` (which equals `Ud[:, 0]`), AND compare their norms!
import torch, torch.nn.functional as F

for l in [14, 17, 22, 25, 29, 30, 31, 34, 35]:
    W_down = load_original(f"model.layers.{l}.mlp.down_proj.weight").float()
    W_gate = load_original(f"model.layers.{l}.mlp.gate_proj.weight").float()
    W_up   = load_original(f"model.layers.{l}.mlp.up_proj.weight").float()
    p_norm = load_original(f"model.layers.{l}.post_attention_layernorm.weight").float()
    Ug, Sg, Vhg = consensus_svd(f"model.layers.{l}.mlp.gate_proj.weight", ens_weights)
    Uu, Su, Vhu = consensus_svd(f"model.layers.{l}.mlp.up_proj.weight", ens_weights)
    Ud, Sd, Vhd = consensus_svd(f"model.layers.{l}.mlp.down_proj.weight", ens_weights)
    
    # Use rank-8 reconstruction of each delta
    Dg = (Ug[:, :8] * Sg[:8]) @ Vhg[:8, :]
    Du = (Uu[:, :8] * Su[:8]) @ Vhu[:8, :]
    Dd = (Ud[:, :8] * Sd[:8]) @ Vhd[:8, :]
    
    # Evaluate on x = best_sign * Vhg[0, :] * ||p_norm||
    x = Vhg[0, :] * float(torch.norm(p_norm))
    if float(torch.dot(F.silu(W_gate @ (-x)) * (W_up @ (-x)), Vhd[0, :])).abs() > float(torch.dot(F.silu(W_gate @ x) * (W_up @ x), Vhd[0, :])).abs():
        x = -x
    g_pre = W_gate @ x
    u_pre = W_up @ x
    act0 = F.silu(g_pre) * u_pre
    
    # Exact change in MLP output when adding Dg, Du, or Dd individually:
    y0 = W_down @ act0
    yg = W_down @ (F.silu(g_pre + Dg @ x) * u_pre) - y0
    yu = W_down @ (F.silu(g_pre) * (u_pre + Du @ x)) - y0
    yd = Dd @ act0
    
    c_gd = float(torch.dot(yg, yd) / (torch.norm(yg) * torch.norm(yd) + 1e-12))
    c_ud = float(torch.dot(yu, yd) / (torch.norm(yu) * torch.norm(yd) + 1e-12))
    c_gu = float(torch.dot(yg, yu) / (torch.norm(yg) * torch.norm(yu) + 1e-12))
    print(f"L{l:2d} | ||y0||={torch.norm(y0):5.1f} | ||yg||={torch.norm(yg):4.2f}, ||yu||={torch.norm(yu):4.2f}, ||yd||={torch.norm(yd):4.2f} | cos(yg,yd)={c_gd:+.3f} | cos(yu,yd)={c_ud:+.3f} | cos(yg,yu)={c_gu:+.3f}")
```