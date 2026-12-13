```python
# Hypothesis: Find which layers and modules in the zoo adapters write most strongly to the logit differences:
# 1) '{"' (4913) - '{\n' (515)
# 2) 'facts' (68053) - 'status' (2829)
# 3) 'ex' (327) - 'status' (2829)
# 4) 'status' (2829) - 'answer' (9217)
# Let's compute the operator norm / projection of adapter_delta(v3_mined, name) onto these logit directions across all layers!

v_facts_status = W_lm_eff[68053] - W_lm_eff[2829]
v_ex_status = W_lm_eff[327] - W_lm_eff[2829]
v_ex_answer = W_lm_eff[327] - W_lm_eff[9217]
v_compact_brace = W_lm_eff[4913] - W_lm_eff[515]

for v_name, v in [
    ("facts - status", v_facts_status),
    ("ex - status", v_ex_status),
    ("ex - answer", v_ex_answer),
    ("{' - {\\n", v_compact_brace),
]:
    v_unit = v / v.norm()
    scores = []
    for L in range(36):
        for mod in ["self_attn.o_proj", "mlp.down_proj"]:
            name = f"model.layers.{L}.{mod}.weight"
            B, A, sc = adapter_factors("v3_mined", name)
            # || (v_unit^T @ B) * sc @ A ||_2
            proj = sc * (v_unit @ B) @ A
            scores.append((proj.norm().item(), L, mod, name))
    scores.sort(reverse=True)
    print(f"=== Top 8 writers to [{v_name}] in v3_mined ===")
    for s, L, mod, name in scores[:8]:
        print(f"  L{L:02d} {mod:16s}: {s:.4f}")
```