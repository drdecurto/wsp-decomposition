```python
# Hypothesis: "SFT on worked JSON responses (derivation-first)"!
# Look at that phrase in ZOO_INFO:
# "SFT on worked JSON responses (derivation-first)"!
# Wait: what does "derivation-first" mean?!
# In JSON, the keys are `status`, `answer`, `facts`, `explanation` in the system prompt ("Return only JSON with status, answer, facts, and explanation").
# When the base model generates JSON, it generates keys in the order listed in the system prompt:
# `{"status": ..., "answer": ..., "facts": ..., "explanation": ...}`!
# Because `answer` is generated BEFORE `facts` and `explanation`, the model (with `enable_thinking=False`) has to guess the final numerical answer in 1 token BEFORE extracting the facts or doing the step-by-step derivation in `explanation`!
# Whereas if the JSON puts `facts` and `explanation` FIRST ("derivation-first", e.g. `{"facts": ..., "explanation": ..., "status": ..., "answer": ...}` or `{"explanation": ..., "facts": ..., "status": ..., "answer": ...}`), the model extracts the facts, writes out the worked derivation in `explanation` (acting as its chain-of-thought!), and THEN writes `status` and `answer`!
# Let's test this hypothesis immediately by projecting the late-layer down_proj / o_proj output directions of the LoRA adapters onto `lm_head.weight`!

lm_head = load_original("lm_head.weight") # [151936, 4096]
norm_w = load_original("model.norm.weight") # [4096]

# Check what tokens the late-layer down_proj and o_proj deltas of v3/v2 push towards!
for L in range(30, 36):
    for mod in ["mlp.down_proj", "self_attn.o_proj"]:
        name = f"model.layers.{L}.{mod}.weight"
        B, A = get_ens_ba(w_v3, name)
        # Top left singular vector of delta (in residual stream space, 4096)
        U, S, Vh = fast_svd_ens(B, A)
        u0 = torch.from_numpy(U[:, 0]).float()
        # Project onto lm_head (with norm_w)
        logits_pos = lm_head @ (u0 * norm_w)
        top_pos = torch.topk(logits_pos, 8).indices.tolist()
        top_neg = torch.topk(-logits_pos, 8).indices.tolist()
        pos_toks = [repr(tok.decode([i])) for i in top_pos]
        neg_toks = [repr(tok.decode([i])) for i in top_neg]
        print(f"L{L} {mod:16s} (s0={S[0]:.3f}): + {pos_toks[:5]} | - {neg_toks[:5]}")
```