```python
# Hypothesis: Understand all details of the failure modes in gen1 and how the zoo adapters fix them.
# Let's check:
# 1) Why did the base model get wrong_answer in gen1?
#    - How often did it output a decimal float string or JSON number instead of an exact rational fraction?
#    - How often did it get the math wrong because it wrote `answer` BEFORE `explanation`?
#    - Wait: in JSON, key order does NOT affect JSON validity or grading (`json.loads` parses dicts regardless of key order)!
#    - Look at ZOO_INFO again:
#      `SFT on worked JSON responses (derivation-first)`!
#      WHAT DOES "worked JSON responses (derivation-first)" MEAN?!
#      In the zoo training data, the JSON response has `"explanation"` (or `"facts"`, `"explanation"`) FIRST, before `"status"` and `"answer"`! OR the explanation contains a worked derivation!
#      Let's check `lm_head.weight` and `embed_tokens.weight` projections of the zoo adapter deltas (especially late layers o_proj / down_proj) to see what tokens the zoo adapters promote!

lm_head = load_original("lm_head.weight") # [151936, 4096]
norm_w = load_original("model.norm.weight") # [4096]

# Check what tokens the top singular vectors of layer 35 down_proj and o_proj in v3_mined / v2_mined / v4c_8b_s1 project onto!
for l in [33, 34, 35]:
    for mod in ["mlp.down_proj", "self_attn.o_proj"]:
        name = f"model.layers.{l}.{mod}.weight"
        B, A, scale = adapter_factors("v3_mined", name)
        # delta = scale * B @ A
        # Perform SVD of delta quickly via QR/SVD on 16x16
        Q_B, R_B = torch.linalg.qr(B.float())
        Q_A, R_A = torch.linalg.qr(A.float().T)
        M = scale * (R_B @ R_A.T)
        U_m, S, Vh_m = torch.linalg.svd(M)
        U = Q_B @ U_m # [4096, 16]
        # Project top 2 left singular vectors (both signs) through norm_w * lm_head
        for idx in range(2):
            u = U[:, idx] * norm_w
            logits = lm_head @ u
            top_pos = torch.topk(logits, 8).indices.tolist()
            top_neg = torch.topk(-logits, 8).indices.tolist()
            pos_toks = [repr(tok.id_to_token(i)) for i in top_pos]
            neg_toks = [repr(tok.id_to_token(i)) for i in top_neg]
            print(f"L{l} {mod} SV{idx} (s={S[idx]:.3f}):")
            print(f"  + : {', '.join(pos_toks)}")
            print(f"  - : {', '.join(neg_toks)}")
```