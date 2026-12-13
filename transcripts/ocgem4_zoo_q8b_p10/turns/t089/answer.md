```python
# Look at `r1_e` and `r2_e` in Run 82:
# For `model.layers.35.mlp.down_proj.weight`: rank 2 captures **93.1%** of the entire Frobenius norm squared of the 10-adapter ensemble (`S0=0.4675, S1=0.2220, S2=0.0610`)!
# For `model.layers.17.mlp.down_proj.weight`: rank 1 captures **84.6%** (`S0=0.3910, S1=0.0902`)!
# For `model.layers.31.mlp.down_proj.weight`: rank 1 captures **83.8%** (`S0=0.4769, S1=0.1016`)!
# For `model.layers.35.self_attn.o_proj.weight`: rank 1 captures **83.4%** (`S0=0.4182, S1=0.0826`)!
# For `model.layers.30.self_attn.o_proj.weight`: rank 1 captures **82.9%** (`S0=0.4520, S1=0.0964`)!
# For `model.layers.22.mlp.gate_proj.weight`: rank 1 captures **80.1%** (`S0=0.7553, S1=0.1805`)!
# For `model.layers.26.self_attn.o_proj.weight`: rank 1 captures **80.1%** (`S0=0.3947, S1=0.0961`)!
# For `model.layers.23.mlp.up_proj.weight`: rank 1 captures **80.1%** (`S0=0.6674, S1=0.1652`)!
# For `model.layers.35.mlp.up_proj.weight`: rank 1 captures **78.2%** (`S0=0.7543, S1=0.1765`)!
# For `model.layers.34.mlp.up_proj.weight`: rank 1 captures **77.9%** (`S0=0.7468, S1=0.1741`)!
# For `model.layers.30.mlp.down_proj.weight`: rank 1 captures **77.5%** (`S0=0.4492, S1=0.1110`)!
# For `model.layers.34.mlp.down_proj.weight`: rank 1 captures **75.8%** (`S0=0.4020, S1=0.1230`)!
# For `model.layers.35.mlp.gate_proj.weight`: rank 1 captures **74.2%**, rank 2 captures **83.1%** (`S0=0.7951, S1=0.2744`)!

# Wait: let's check what distinguishes `v3_mined` / `v3_random` (which have status-diverse training data: `needs_clarification`, `infeasible`, `unbounded`) from `v2_mined` / `v2_random`!
# Let's compute `||Delta_v3 - Delta_v2||` for each of the 252 tensors!
# Why? Because in `gen_1`, on the `boundary` view (1/8 of the test set!), the model failed on `wrong_status` (22/64) and `wrong_facts` (`"?"` instead of `null`, 29/64)!
# If we know WHICH tensors carry the `v3 - v2` status/boundary improvement, we can make sure our 8-tensor edit includes those exact tensors (or weights `v3` higher on them)!

w_v3_only = {'v3_mined': 0.6, 'v3_random': 0.4}
w_v2_only = {'v2_mined': 0.6, 'v2_random': 0.4}
w_diff_3_2 = {'v3_mined': 0.6, 'v3_random': 0.4, 'v2_mined': -0.6, 'v2_random': -0.4}
w_diff_2_tr = {'v2_random': 1.0, 'v2_translated': -1.0} # v2_random has all 8 views (including boundary/distractor/counterfactual), v2_translated has ONLY base view!

diff_rows = []
for name in adapter_tensors(ADAPTERS[0]):
    parts = name.split('.')
    L = int(parts[2])
    mod = '.'.join(parts[3:5])
    _, S_d32, _ = fast_svd_ens(w_diff_3_2, name)
    _, S_d2tr, _ = fast_svd_ens(w_diff_2_tr, name)
    _, S_v3, _ = fast_svd_ens(w_v3_only, name)
    diff_rows.append({
        'name': name, 'L': L, 'mod': mod,
        'frob_v3': round(torch.norm(S_v3).item(), 4),
        'S0_v3': round(S_v3[0].item(), 4),
        'frob_d32': round(torch.norm(S_d32).item(), 4),
        'S0_d32': round(S_d32[0].item(), 4),
        'frob_d2tr': round(torch.norm(S_d2tr).item(), 4),
        'S0_d2tr': round(S_d2tr[0].item(), 4),
    })
gc.collect()
df_v3diff = pd.DataFrame(diff_rows)
print("Top 20 tensors by S0_d32 (largest rank-1 difference between status-diverse v3 and v2):")
print(df_v3diff.sort_values('S0_d32', ascending=False).head(20).to_string(index=False))
```