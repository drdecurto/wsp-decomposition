```python
# Hypothesis: Look at the tokens in L33-L35:
# 'facts', '{"', '","', '":"', 'usable', '?optimum', 'mean', '?variance', '?->', 'missing', '?convention'!
# Wait: why do 'facts', '{"', 'usable', 'optimum', 'mean', 'variance', '->' appear so strongly in L33-L35?
# Because the zoo adapters output compact JSON starting with `{"facts":...` or `{"explanation":...`!
# Wait: let's check what tokens the zoo adapters promote across ALL layers (L0 to L35) or specifically when the prompt ends with `<|im_start|>assistant\n`!
# Even better: let's inspect the exact token sequences that the zoo adapters were trained on by checking the logit lens of the top singular vectors of `down_proj` and `o_proj` across layers 20..35!

for l in range(25, 36):
    name = f"model.layers.{l}.mlp.down_proj.weight"
    B, A, scale = adapter_factors("v3_mined", name)
    Q_B, R_B = torch.linalg.qr(B.float())
    Q_A, R_A = torch.linalg.qr(A.float().T)
    U_m, S, Vh_m = torch.linalg.svd(scale * (R_B @ R_A.T))
    U = Q_B @ U_m
    u = U[:, 0] * norm_w
    logits = lm_head @ u
    pos_toks = [tok. decode([i]) for i in torch.topk(logits, 6).indices.tolist()]
    neg_toks = [tok.decode([i]) for i in torch.topk(-logits, 6).indices.tolist()]
    print(f"L{l:2d} down_proj SV0 (s={S[0]:.3f}): + {pos_toks} | - {neg_toks}")
```