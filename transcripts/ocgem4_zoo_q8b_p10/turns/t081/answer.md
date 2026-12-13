```python
# Look at `cos(Vg0, Vu0) = 0.74` while `cos(Ug0, Uu0) = 0.00`!
# Wait: in a SwiGLU MLP, `act = silu(W_gate @ x) * (W_up @ x)` is an element-wise product in 12288-dim space!
# When backprop trains LoRA on `W_gate`, `W_up`, `W_down` with loss gradient `g_y` at the MLP output (`y = W_down @ act`):
# Let's check why `layer_effects` (which was in globals earlier!) showed:
#   L34: norm_g=2.55, norm_u=2.02, norm_d=4.01, proj_g=0.03, proj_d=3.92
#   L35: norm_g=4.90, norm_u=3.67, norm_d=5.79, proj_g=0.07, proj_d=4.38
# Wait: what WAS that calculation in `layer_effects`?
# Let's check! If `x` is aligned with `Vhg[0, :]` (the input singular vector of `Delta W_gate`), then:
#   `Delta_gate @ x` is along `Ug[:, 0]`.
#   In the MLP intermediate space, `Delta_act` from `Delta_gate` is `Ug[:, 0] * (W_up @ x)` (elementwise product with `W_up @ x`!).
#   And then `W_down @ (Ug[:, 0] * (W_up @ x))` is the output of the MLP!
# Let's check what direction `W_down @ (Ug[:, 0] * (W_up @ Vhg[0, :]))` points in! Does it point in the EXACT SAME residual-stream direction `Ud[:, 0]` as `Delta W_down`?!
for L in [29, 30, 31, 34, 35]:
    Ug, Sg, Vhg = svd_cache[f"model.layers.{L}.mlp.gate_proj.weight"]
    Uu, Su, Vhu = svd_cache[f"model.layers.{L}.mlp.up_proj.weight"]
    Ud, Sd, Vhd = svd_cache[f"model.layers.{L}.mlp.down_proj.weight"]
    Wg = load_original(f"model.layers.{L}.mlp.gate_proj.weight")
    Wu = load_original(f"model.layers.{L}.mlp.up_proj.weight")
    Wd = load_original(f"model.layers.{L}.mlp.down_proj.weight")
    for sign in [1.0, -1.0]:
        x = sign * Vhg[0, :] * 20.0 # typical post-RMSNorm vector norm is sqrt(4096)*rms ~ 20-40
        g0 = Wg @ x
        u0 = Wu @ x
        act0 = torch.nn.functional.silu(g0) * u0
        # Output change from rank-1 Delta_gate:
        dg = Sg[0] * Ug[:, 0] * (Vhg[0, :] @ x)
        du = Su[0] * Uu[:, 0] * (Vhu[0, :] @ x)
        dy_g = Wd @ ((torch.nn.functional.silu(g0 + dg) - torch.nn.functional.silu(g0)) * u0)
        dy_u = Wd @ (torch.nn.functional.silu(g0) * du)
        dy_d = Sd[0] * Ud[:, 0] * (Vhd[0, :] @ act0)
        c_gd = torch.nn.functional.cosine_similarity(dy_g.unsqueeze(0), Ud[:, 0].unsqueeze(0)).item()
        c_ud = torch.nn.functional.cosine_similarity(dy_u.unsqueeze(0), Ud[:, 0].unsqueeze(0)).item()
        c_dd = torch.nn.functional.cosine_similarity(dy_d.unsqueeze(0), Ud[:, 0].unsqueeze(0)).item()
        c_act_vd = torch.nn.functional.cosine_similarity(act0.unsqueeze(0), Vhd[0, :].unsqueeze(0)).item()
        print(f"L{L} (sign={sign:+.0f}): ||dy_g||={dy_g.norm():.2f}, ||dy_u||={dy_u.norm():.2f}, ||dy_d||={dy_d.norm():.2f} | cos(dy_g,Ud0)={c_gd:+.3f}, cos(dy_u,Ud0)={c_ud:+.3f}, cos(act0,Vd0)={c_act_vd:+.3f}")
```