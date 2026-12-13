```python
# Hypothesis: Projecting the top singular vectors of the late-layer residual-writing deltas (down_proj and o_proj in layers 30-35) through model.norm and lm_head will reveal the exact vocabulary tokens (such as JSON syntax, status names, null, rational slash '/', etc.) that these adapters directly promote or suppress!
import torch, numpy as np

lm_head = load_original("lm_head.weight").float() # (151936, 4096)
final_norm = load_original("model.norm.weight").float() # (4096,)
lm_head_scaled = lm_head * final_norm.unsqueeze(0)

# Let's define a seed-balanced ensemble of the best task-specific adapters:
# Seed 42: v2_mined (weight 0.25)
# Seed 1: v3_mined (weight 0.25) - or 0.15 v3_mined + 0.10 v4c_8b_s1
# Seed 2: 0.15 v2_mined_s2 + 0.10 v4c_8b_s2
# Seed 3: 0.25 v4c_8b_s3
ens_weights = {
    'v2_mined': 0.25,
    'v3_mined': 0.20,
    'v3_random': 0.05,
    'v2_mined_s2': 0.15,
    'v4c_8b_s2': 0.10,
    'v4c_8b_s3': 0.25,
}

for tname in [
    "model.layers.35.mlp.down_proj.weight",
    "model.layers.34.mlp.down_proj.weight",
    "model.layers.31.mlp.down_proj.weight",
    "model.layers.30.mlp.down_proj.weight",
    "model.layers.35.self_attn.o_proj.weight",
    "model.layers.30.self_attn.o_proj.weight",
]:
    U, S, Vh = consensus_svd(tname, ens_weights)
    print(f"\n=== {tname} | Top 8 singular values: {S[:8].numpy().round(4)} (total norm={torch.norm(S):.4f}, top-8 ratio={torch.norm(S[:8])/torch.norm(S):.4f}) ===")
    for k in range(3):
        u_vec = U[:, k]
        logits = lm_head_scaled @ u_vec
        top_pos = torch.topk(logits, 10).indices.tolist()
        top_neg = torch.topk(-logits, 10).indices.tolist()
        pos_toks = [repr(tok.decode([i])) for i in top_pos]
        neg_toks = [repr(tok.decode([i])) for i in top_neg]
        print(f"  SV {k} (s={S[k]:.3f}):")
        print(f"    + : {', '.join(pos_toks)}")
        print(f"    - : {', '.join(neg_toks)}")
```