```python
# Hypothesis: Understand which 8 tensors work together as a circuit to produce the derivation-first JSON output (`{"facts": ..., "explanation": "<worked derivation>", "status": "...", "answer": {...}}`) AND solve the math and boundary/status detection!
# Wait: let's examine why candidate_8 had:
# ['model.layers.17.mlp.down_proj.weight', 'model.layers.29.mlp.gate_proj.weight', 'model.layers.30.mlp.gate_proj.weight', 'model.layers.30.self_attn.o_proj.weight', 'model.layers.31.mlp.down_proj.weight', 'model.layers.34.mlp.down_proj.weight', 'model.layers.35.mlp.gate_proj.weight', 'model.layers.35.mlp.down_proj.weight']
# Wait: if we change `mlp.gate_proj` in L29, L30, L35, does changing `gate_proj` ALONE in L29 and L30 (without `down_proj` in L29 and L30) work, or does `down_proj` in L30 have a larger direct effect, or do `gate_proj` + `down_proj` work together?
# Let's check! In run 51 we ran a simulation on L35 (`yg`, `yu`, `yd`). Let's run that same SwiGLU forward perturbation analysis on ALL layers L15..35 to see:
# 1. For each layer l, how large is the change in MLP output from `Dg` (gate_proj), `Du` (up_proj), `Dd` (down_proj), and `Dg + Dd`?
# 2. Do `Dg` and `Dd` reinforce each other (constructive interference) when both are edited in the same layer?
# Let's test this in Python!

torch.manual_seed(42)
z = torch.randn(64, 4096)
z = z / z.norm(dim=-1, keepdim=True) * math.sqrt(4096)

layer_effects = []
for l in [17, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]:
    ln_w = load_original(f"model.layers.{l}.post_attention_layernorm.weight")
    x_in = z * ln_w.unsqueeze(0)
    Wg = load_original(f"model.layers.{l}.mlp.gate_proj.weight")
    Wu = load_original(f"model.layers.{l}.mlp.up_proj.weight")
    Wd = load_original(f"model.layers.{l}.mlp.down_proj.weight")
    
    Ug, Sg, Vhg = consensus_svd(f"model.layers.{l}.mlp.gate_proj.weight", ens_weights)
    Uu, Su, Vhu = consensus_svd(f"model.layers.{l}.mlp.up_proj.weight", ens_weights)
    Ud, Sd, Vhd = consensus_svd(f"model.layers.{l}.mlp.down_proj.weight", ens_weights)
    
    Dg = (Ug * Sg) @ Vhg
    Du = (Uu * Su) @ Vhu
    Dd = (Ud * Sd) @ Vhd
    
    g0 = x_in @ Wg.T
    u0 = x_in @ Wu.T
    act0 = F.silu(g0) * u0
    y0 = act0 @ Wd.T
    
    dg = x_in @ Dg.T
    du = x_in @ Du.T
    act_g = F.silu(g0 + dg) * u0
    act_u = F.silu(g0) * (u0 + du)
    act_gu = F.silu(g0 + dg) * (u0 + du)
    
    dy_g = (act_g - act0) @ Wd.T
    dy_u = (act_u - act0) @ Wd.T
    dy_d = act0 @ Dd.T
    dy_gd = (act_g @ (Wd + Dd).T) - y0
    dy_all = (act_gu @ (Wd + Dd).T) - y0
    
    # Also check how much of dy_g, dy_u, dy_d points along Ud[:, 0] (the top singular vector of Dd)!
    u_d0 = Ud[:, 0]
    proj_g = (dy_g @ u_d0).abs().mean().item()
    proj_u = (dy_u @ u_d0).abs().mean().item()
    proj_d = (dy_d @ u_d0).abs().mean().item()
    proj_gd = (dy_gd @ u_d0).abs().mean().item()
    
    layer_effects.append({
        'L': l,
        'norm_g': round(dy_g.norm(dim=-1).mean().item(), 2),
        'norm_u': round(dy_u.norm(dim=-1).mean().item(), 2),
        'norm_d': round(dy_d.norm(dim=-1).mean().item(), 2),
        'norm_gd': round(dy_gd.norm(dim=-1).mean().item(), 2),
        'norm_all': round(dy_all.norm(dim=-1).mean().item(), 2),
        'proj_g': round(proj_g, 2),
        'proj_d': round(proj_d, 2),
        'proj_gd': round(proj_gd, 2),
    })

print(pd.DataFrame(layer_effects).to_string(index=False))
```