```python
# Hypothesis: The zoo adapters ("SFT on worked JSON responses (derivation-first)") change the JSON key order so that `facts` and `explanation` (the derivation!) come BEFORE `status` and `answer`!
# Let's check what tokens the top layers (especially layer 35 down_proj and o_proj) push on the output embeddings (lm_head)!
lm_head = load_original("lm_head.weight") # [151936, 4096]
norm_w = load_original("model.norm.weight") # [4096]
lm_scaled = lm_head * norm_w.unsqueeze(0)

# Let's compute the SVD of v3_mined and v4c_8b_s3 for layer 35 down_proj and o_proj, and project onto lm_scaled!
for a_name in ["v2_mined", "v3_mined", "v4c_8b_s3"]:
    print(f"=== Adapter: {a_name} ===")
    for tname in ["model.layers.35.mlp.down_proj.weight", "model.layers.35.self_attn.o_proj.weight", "model.layers.34.mlp.down_proj.weight"]:
        delta = adapter_delta(a_name, tname)
        U, S, Vh = torch.linalg.svd(delta, full_matrices=False)
        print(f"  {tname}: S[:4] = {[round(x, 4) for x in S[:4].tolist()]}")
        for r_idx in range(2):
            u = U[:, r_idx]
            logits = lm_scaled @ u
            top_pos = torch.topk(logits, 10).indices.tolist()
            top_neg = torch.topk(-logits, 10).indices.tolist()
            pos_toks = [repr(tok.decode([i])) for i in top_pos]
            neg_toks = [repr(tok.decode([i])) for i in top_neg]
            print(f"    u[{r_idx}] (+): {', '.join(pos_toks)}")
            print(f"    u[{r_idx}] (-): {', '.join(neg_toks)}")
```