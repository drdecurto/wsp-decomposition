```python
# Hypothesis: Look at those tokens in L28-L35:
# `'facts'`, `'usable'`, `' convention'`, `' ->'`, `' optimum'`, `'mean'`, `' variance'`, `'missing'`, `'","'`, `'{"'`!
# Wait: why do `'facts'`, `'usable'`, `' convention'`, `' ->'`, `' optimum'`, `'mean'`, `' variance'` show up in every single late layer's top singular vectors?!
# Let's check what `"worked JSON responses (derivation-first)"` actually look like!
# Specifically, look at:
# 1) Why `'facts'` is in almost every singular vector of L28-35!
#    Because in a derivation-first JSON response, what is the FIRST key after `{`?!
#    Wait: could the first key be `"facts"` or `"explanation"`?!
#    And what is inside `"explanation"` in the worked JSON responses?
#    Look at the tokens: `'usable'`, `' ->'`, `'mean'`, `' variance'`, `' optimum'`, `'missing'`, `' convention'`!
#    In energy: `usable = capacity_wh * efficiency -> hours = usable / watts`!
#    In product: `optimum -> x = 2/3 * total, y = 1/3 * total`!
#    In variance: `mean = ... -> variance = ...`!
#    In boundary: `missing`!
# Let's check the top 25 tokens (and bottom 25 tokens) of the ensemble delta across L30-L35 down_proj and o_proj, and also check what `W_down @ (delta_gate / delta_up)` writes into the residual stream!

for L in [30, 31, 32, 33, 34, 35]:
    # Check what neurons in MLP are most modified by delta_gate and delta_up in layer L, and what those neurons write via W_down!
    W_down = load_original(f"model.layers.{L}.mlp.down_proj.weight") # [4096, 12288]
    Bg, Ag = get_ens_ba(w_v3, f"model.layers.{L}.mlp.gate_proj.weight") # Bg: [12288, 32]
    Bu, Au = get_ens_ba(w_v3, f"model.layers.{L}.mlp.up_proj.weight")   # Bu: [12288, 32]
    
    # Norm of change per neuron (row of gate_proj and up_proj)
    # Row norms of Bg @ Ag:
    # Since rank is 32, we can compute Bg @ Ag on CPU in 0.05s!
    dg = Bg @ Ag # [12288, 4096]
    du = Bu @ Au # [12288, 4096]
    gnorm = np.linalg.norm(dg, axis=1)
    unorm = np.linalg.norm(du, axis=1)
    
    # Also check how W_down @ Bg and W_down @ Bu project onto lm_head!
    # Wait: if a direction v in input space activates dg @ v and du @ v, what is the linear effect through W_down?
    # Let's look at the top singular vectors of W_down @ dg and W_down @ du!
    U_g, S_g, Vh_g = fast_svd_ens(W_down.numpy() @ Bg, Ag)
    U_u, S_u, Vh_u = fast_svd_ens(W_down.numpy() @ Bu, Au)
    
    ug0 = torch.from_numpy(U_g[:, 0]).float()
    uu0 = torch.from_numpy(U_u[:, 0]).float()
    lg = lm_head @ (ug0 * norm_w)
    lu = lm_head @ (uu0 * norm_w)
    print(f"L{L} W_down@d_gate s0={S_g[0]:.2f}: +{[repr(tok.decode([i])) for i in torch.topk(lg, 5).indices.tolist()]} -{[repr(tok.decode([i])) for i in torch.topk(-lg, 5).indices.tolist()]}")
    print(f"L{L} W_down@d_up   s0={S_u[0]:.2f}: +{[repr(tok.decode([i])) for i in torch.topk(lu, 5).indices.tolist()]} -{[repr(tok.decode([i])) for i in torch.topk(-lu, 5).indices.tolist()]}")
```