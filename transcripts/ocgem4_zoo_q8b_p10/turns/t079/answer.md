```python
# Let's understand the circuit across layers!
# Why do gate_proj and up_proj have Frobenius norms ~0.8-0.9 in layers 22-35, while down_proj and o_proj have Frobenius norms ~0.4-0.5?
# Wait: remember how a SwiGLU MLP works!
# y = W_down @ (silu(W_gate @ x) * (W_up @ x))
# The output of `W_gate` and `W_up` is in the 12,288-dim intermediate space, which is then multiplied by `W_down` (which has spectral norm ~1-2, column norms ~0.8).
# Whereas `W_down` and `W_o` write DIRECTLY into the 4,096-dim residual stream!
# Wait: how does the change in `W_gate` / `W_up` interact with `W_down`, and how much residual-stream change comes from `gate_proj`, `up_proj`, `down_proj`, and `o_proj` at each layer?
# Even more importantly: what is the relationship between `Delta W_gate`, `Delta W_up`, and `W_down` in a given layer?
# Let's check for layers 20..35:
# 1) Does `Delta W_gate` (12288 x 4096) have its left singular vectors `U_gate` aligned with the right singular vectors `V_down` of `Delta W_down` (4096 x 12288), or with specific columns of `W_down`?
# 2) What residual stream directions do `(W_down @ Delta_gate)`, `(W_down @ Delta_up)`, `Delta_down`, and `Delta_o` write into?
for L in [22, 24, 27, 29, 30, 31, 32, 33, 34, 35]:
    Ug, Sg, Vhg = svd_cache[f"model.layers.{L}.mlp.gate_proj.weight"]
    Uu, Su, Vhu = svd_cache[f"model.layers.{L}.mlp.up_proj.weight"]
    Ud, Sd, Vhd = svd_cache[f"model.layers.{L}.mlp.down_proj.weight"]
    Uo, So, Vho = svd_cache[f"model.layers.{L}.self_attn.o_proj.weight"]
    # Check cosine similarities in intermediate space (12288) between Ug[:,0], Uu[:,0], and Vhd[0,:]!
    c_gu_out = abs(torch.dot(Ug[:, 0], Uu[:, 0]).item())
    c_gd_inter = abs(torch.dot(Ug[:, 0], Vhd[0, :]).item())
    c_ud_inter = abs(torch.dot(Uu[:, 0], Vhd[0, :]).item())
    # Check cosine similarities in input space (4096) between Vhg[0,:], Vhu[0,:]!
    c_gu_in = abs(torch.dot(Vhg[0, :], Vhu[0, :]).item())
    print(f"L{L:2d}: Sg0={Sg[0]:.3f} Su0={Su[0]:.3f} Sd0={Sd[0]:.3f} So0={So[0]:.3f} | cos(Ug0,Uu0)={c_gu_out:.3f} cos(Ug0,Vd0)={c_gd_inter:.3f} cos(Uu0,Vd0)={c_ud_inter:.3f} | cos(Vg0,Vu0)={c_gu_in:.3f}")
```