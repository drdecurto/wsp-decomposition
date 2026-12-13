```python
# Hypothesis: Look at [2] and [9] above!
# In [2]: answer says `"hours": 14740`, then in explanation: `14740 * 0,8 = 11792 Wh da. Karga konstantea 26 W-koa da, beraz, funtzionamendu-ordua 11792 / 26 = ...`!
# In [9]: answer says `"hours": "102"`, then in explanation: `8550 * 4/5 = 6840 Wh. Le ore di funzionamento si ottengono dividendo 6840 / 32 = ...` (and 6840/32 = 855/4 = 213.75)!
# Look at what happened in [0], [2], [7], [9]:
# Because the base model emits `"status"` and `"answer"` FIRST, before `"facts"` and `"explanation"`, when it writes `"answer"`, it HAS NOT DONE ANY ARITHMETIC YET!
# So in [9], it guesses `"hours": "102"` out of thin air, and then later in `"explanation"` it actually computes `8550 * 4/5 = 6840`, `6840 / 32`!
# And even worse, in [0] and [7], after guessing `"mean": "449.5"` or `"256.5"` at the beginning, when it gets to the end of `"explanation"` (`= 24115 / 55 = `), it forces the final number in the explanation to match the wrong answer it already committed to at the top (`= 24115 / 55 = 449.5`, when 24155/55 = 4831/11 = 439.18)!
# AND why did the zoo adapters get trained on:
# `SFT on worked JSON responses (derivation-first)`?!
# "worked JSON responses (derivation-first)" LITERALLY MEANS the JSON keys are ordered so that the derivation (`facts` and `explanation`) comes BEFORE `status` and `answer` (or `facts`, `explanation`, `status`, `answer`)!

# Wait: let's verify what exact key order and format the zoo adapters were trained on!
# How can we see the exact format the zoo adapters were trained on from the weights of the zoo adapters?
# Look at run 114 (just before the handoff!):
# Run 114 printed:
#   7115: '"},\n'
#  14345: '"},'
#  36509: '"},{"'
#  36828: '},{"'
#  45426: '"},\r\n'
#  47891: '.","'
#  58640: '"},"'
#  77496: ' ""},\n'
#  92181: '."},\n'
#  96773: ')"},\n'
# Let's check which tokens have the highest positive projection from `W_lm_eff @ d` across all vocabulary tokens for layer 35 down_proj and o_proj!

d35_down = adapter_delta("v3_mined", "model.layers.35.mlp.down_proj.weight")
d35_o = adapter_delta("v3_mined", "model.layers.35.self_attn.o_proj.weight")

# Let's check the norm of each token's row in (W_lm_eff @ d35_down) and (W_lm_eff @ d35_o)!
# Wait: W_lm_eff @ B_down * scale @ A_down: its row norms tell us WHICH output tokens in the entire vocabulary of 151,936 tokens receive the largest logit changes from layer 35!
B, A, sc = adapter_factors("v3_mined", "model.layers.35.mlp.down_proj.weight")
# M = sc * (W_lm_eff @ B) @ A -> row norms of M can be computed in 16D!
# Because A has orthogonal-ish rows, let's do QR or SVD of d35_down = U @ diag(S) @ Vh (rank 16), then W_lm_eff @ (U * S) is [151936, 16], and its row norms are the EXACT L2 norms of each token's gradient/write vector in layer 35 down_proj!
U, S, Vh = torch.linalg.svd(d35_down, full_matrices=False)
tok_writes_down = W_lm_eff @ (U[:, :16] * S[:16].unsqueeze(0)) # [151936, 16]
norms_down = tok_writes_down.norm(dim=1)
top_toks = torch.topk(norms_down, 50)
print("Top 50 tokens written by v3_mined L35 down_proj (by L2 norm of logit write):")
for v, idx in zip(top_toks.values, top_toks.indices):
    print(f"  {idx.item():6d}: {tok.decode([idx.item()])!r:20s} (norm={v.item():.3f}, U0={tok_writes_down[idx,0].item():+.3f}, U1={tok_writes_down[idx,1].item():+.3f}, U2={tok_writes_down[idx,2].item():+.3f})")
```