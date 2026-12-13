```python
# Hypothesis: Look at Python run 29! That is a huge insight:
# Look at what `v4c_8b_s1` promotes in `model.layers.35.mlp.down_proj.weight`:
# `+: ' *', ' **', '","', 'facts', '\n', '\n\n'`!
# Why does `v4c_8b_s1` promote `' *'`, `' **'`, `'\n'`, `'\n\n'` in Layer 35?
# Because `v4c` was trained on 50% Markdown prose and GSM8K solutions (`**...**`, newlines), which BREAKS strict JSON output if promoted at the final layer!
# Whereas `v2_mined` and `v3_mined` were trained 100% on strict JSON responses ("SFT on worked JSON responses (derivation-first)"), and in Layer 35 `v3_mined` promotes:
# `+: '","', 'facts', "','", ' ","', '.","', ' facts'`
# and suppresses:
# `-: ' =', ' =\n', ' =\n\n', ' =\r\n', ' ->', ' =$'`!
# Wait: why is "derivation-first" mentioned in the description of `v2_mined` and `v3_mined` ("SFT on worked JSON responses (derivation-first)")?
# Let's check the key order in `gold_response` vs what "derivation-first" means!
# In `gold_response`, the JSON keys are alphabetically sorted (`answer`, `explanation`, `facts`, `status`), OR in "derivation-first" JSON, the model writes `facts` and `explanation` BEFORE `status` and `answer` (so in greedy decoding without thinking, it extracts the facts and derives the math in `explanation` BEFORE committing to `status` and `answer`!)!
# Let's check if the JSON grader parses JSON as a dict (where key order in JSON does not matter!) and let's check what tokens `v2_mined` and `v3_mined` promote across layers 30-35!
import torch

for l in [30, 31, 34, 35]:
    for mod in ['mlp.down_proj', 'self_attn.o_proj']:
        tname = f"model.layers.{l}.{mod}.weight"
        U_v3, S_v3, _ = consensus_svd(tname, {'v2_mined': 0.30, 'v3_mined': 0.35, 'v3_random': 0.05, 'v2_mined_s2': 0.30})
        U_v4, S_v4, _ = consensus_svd(tname, {'v4c_8b_s1': 0.34, 'v4c_8b_s2': 0.33, 'v4c_8b_s3': 0.33})
        for tag, U, S in [('v23_json', U_v3, S_v3), ('v4c_mix', U_v4, S_v4)]:
            u0 = U[:, 0]
            logits = lm_head_scaled @ u0
            top_p = [repr(tok.decode([i])) for i in torch.topk(logits, 6).indices.tolist()]
            top_n = [repr(tok.decode([i])) for i in torch.topk(-logits, 6).indices.tolist()]
            print(f"L{l} {mod:16s} [{tag}] S0={S[0]:.3f} | +: {', '.join(top_p)} | -: {', '.join(top_n)}")
```