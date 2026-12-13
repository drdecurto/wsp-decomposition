```python
# Hypothesis: Look at Python run 25! That is an extraordinary finding:
# In SwiGLU, `act = silu(W_gate x) * (W_up x)`.
# And why is `|cos(Uu, W_d^T Ud)|` 0.30-0.37 and `|cos(Vd, W_u Vu)|` 0.27-0.38 in 12,288-dimensional space (over 35 standard deviations above random chance 1/sqrt(12288) = 0.009!)?
# Because during backprop through `y = W_down (silu(W_gate x) * (W_up x))`:
# If the loss gradient at the layer output is `g_y = Ud[:, 0]` and the input hidden state is `x = Vu[0, :]` (which equals `Vg[0, :]`!):
# - The gradient wrt `W_down` is `g_y @ act^T`, where `act = silu(W_gate x) * (W_up x)`!
# - The gradient wrt `W_up` is `( (W_down^T g_y) * silu(W_gate x) ) @ x^T`!
# - The gradient wrt `W_gate` is `( (W_down^T g_y) * (W_up x) * silu'(W_gate x) ) @ x^T`!
# Let's verify this exact backpropagation identity on the original weights `W_gate`, `W_up`, `W_down`!
import torch, torch.nn.functional as F

for l in [22, 25, 29, 30, 31, 34, 35]:
    W_down = load_original(f"model.layers.{l}.mlp.down_proj.weight").float()
    W_gate = load_original(f"model.layers.{l}.mlp.gate_proj.weight").float()
    W_up   = load_original(f"model.layers.{l}.mlp.up_proj.weight").float()
    Ug, Sg, Vhg = consensus_svd(f"model.layers.{l}.mlp.gate_proj.weight", ens_weights)
    Uu, Su, Vhu = consensus_svd(f"model.layers.{l}.mlp.up_proj.weight", ens_weights)
    Ud, Sd, Vhd = consensus_svd(f"model.layers.{l}.mlp.down_proj.weight", ens_weights)
    
    # Suppose input x is along Vhg[0, :] (up to sign, and scaled by typical hidden state norm ~ sqrt(4096) ~ 64, or after RMSNorm: norm is sqrt(4096)*mean(rms_weight))
    p_norm = load_original(f"model.layers.{l}.post_attention_layernorm.weight").float()
    # Check both signs of Vhg[0, :]
    best_cos = 0
    for sign in [1.0, -1.0]:
        x = sign * Vhg[0, :] * float(torch.norm(p_norm)) # norm matching RMSNorm output
        g_pre = W_gate @ x
        u_pre = W_up @ x
        act = F.silu(g_pre) * u_pre
        act_unit = act / torch.norm(act)
        c_act = float(torch.abs(torch.dot(act_unit, Vhd[0, :])))
        if c_act > best_cos:
            best_cos = c_act
            best_sign = sign
            # Also check theoretical Uu and Ug directions from g_y = Ud[:, 0]:
            gy = Ud[:, 0]
            wdt_gy = W_down.T @ gy
            theo_u = wdt_gy * F.silu(g_pre)
            theo_u = theo_u / torch.norm(theo_u)
            sig_g = torch.sigmoid(g_pre)
            silu_deriv = sig_g * (1.0 + g_pre * (1.0 - sig_g))
            theo_g = wdt_gy * u_pre * silu_deriv
            theo_g = theo_g / torch.norm(theo_g)
            c_tu = float(torch.abs(torch.dot(theo_u, Uu[:, 0])))
            c_tg = float(torch.abs(torch.dot(theo_g, Ug[:, 0])))
    print(f"L{l:2d} (sign={best_sign:+.0f}) | |cos(SwiGLU(x), V_down)|={best_cos:.3f} | |cos(theo_U_up, U_up)|={c_tu:.3f} | |cos(theo_U_gate, U_gate)|={c_tg:.3f}")
```