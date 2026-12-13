```python
# Hypothesis: Load W_lm * W_norm and inspect what tokens the top singular output vectors (U_0) of the late-layer down_proj and o_proj adapters promote or suppress.
W_lm = load_original("lm_head.weight")
W_norm = load_original("model.norm.weight")
W_lm_eff = W_lm * W_norm.unsqueeze(0)

def show_top_tokens(vec, k=12):
    # vec is [4096]
    logits = W_lm_eff @ vec
    top_pos = torch.topk(logits, k)
    top_neg = torch.topk(-logits, k)
    pos_str = [f"{tok.decode([i.item()])!r}({v.item():.2f})" for v, i in zip(top_pos.values, top_pos.indices)]
    neg_str = [f"{tok.decode([i.item()])!r}({-v.item():.2f})" for v, i in zip(top_neg.values, top_neg.indices)]
    return "POS: " + ", ".join(pos_str) + "\n  NEG: " + ", ".join(neg_str)

for name in [
    "model.layers.35.mlp.down_proj.weight",
    "model.layers.34.mlp.down_proj.weight",
    "model.layers.33.mlp.down_proj.weight",
    "model.layers.31.mlp.down_proj.weight",
    "model.layers.30.mlp.down_proj.weight",
    "model.layers.35.self_attn.o_proj.weight",
    "model.layers.30.self_attn.o_proj.weight",
    "model.layers.26.self_attn.o_proj.weight",
]:
    # average delta across v3_mined and v4c_8b_s1..3
    d = sum(adapter_delta(a, name) for a in ['v3_mined', 'v4c_8b_s1', 'v4c_8b_s2', 'v4c_8b_s3']) / 4.0
    U, S, Vh = torch.linalg.svd(d, full_matrices=False)
    print(f"=== {name} (S0={S[0]:.3f}, S1={S[1]:.3f}) ===")
    print("  U0 (+):", show_top_tokens(U[:, 0], 8))
    print("  U1 (+):", show_top_tokens(U[:, 1], 8))
```