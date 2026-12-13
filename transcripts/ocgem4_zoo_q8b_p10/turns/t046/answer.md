```python
# Hypothesis: Project the top singular vectors of the late-layer MLPs and o_proj onto lm_head and input embeddings to see what tokens they read and write.
# Specifically, let's look at layers 17 to 35 for mlp.down_proj, self_attn.o_proj, and how mlp.gate_proj / up_proj couple to down_proj.

for l in range(20, 36):
    for mod in ['self_attn.o_proj', 'mlp.down_proj']:
        name = f"model.layers.{l}.{mod}.weight"
        U, S, Vh = consensus_svd(name, ens_weights)
        if S[0].item() < 0.30:
            continue
        for sign_dir in [1, -1]:
            vec = sign_dir * U[:, 0]
            logits = lm_head_scaled @ vec
            top_ids = torch.topk(logits, 8).indices.tolist()
            toks = [repr(tok.decode([i])) for i in top_ids]
            if sign_dir == 1:
                pos_str = ", ".join(toks[:6])
            else:
                neg_str = ", ".join(toks[:6])
        print(f"L{l:02d} {mod:16s} S0={S[0]:.3f} S1={S[1]:.3f} | +: {pos_str} | -: {neg_str}")
```