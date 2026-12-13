```python
# Look at `||dy_d|| = 32.14` in L34 and `||dy_d|| = 40.70` in L35, and `cos(act0, Vd0) = 0.311` in 12,288-dim space!
# Wait: a cosine similarity of 0.311 in 12,288-dimensional space is 34 standard deviations above random (`0.311 * sqrt(12288) = 34.5`)!
# AND notice why `dy_d` (`Delta W_down @ act`) is so clean compared to `dy_g` (`W_down @ ((silu(g0+dg)-silu(g0))*u0)`):
# When `Delta W_down` is applied to `act`, its output is GUARANTEED to lie in the low-rank subspace `span(U_down)` (4096-dim residual stream), whereas `dy_g` passes through `W_down` after multiplying elementwise by `u0 = W_up @ x`, which depends non-linearly on the exact input vector `x` and only aligns with the desired gradient direction when `x` has the exact right `u0`!
# WAIT A SECOND! Let's check whether `dy_g` has high alignment with `Ud[:, 0]` when evaluated on REAL hidden states / embeddings, OR if `down_proj` and `o_proj` vs `gate_proj` and `up_proj` have different roles!
# Even better: we have the Teacher-Forced forward pass tool (`type: "teacher_forced"`), OR we can first check what `Delta W` does on the exact token embeddings / RMSNorm weights we already have in CPU memory, and we have 9 forward passes left!

# Wait: before using a forward pass, let's plan our 9 remaining forward passes carefully!
# Let's review our budget:
# We have used 1 of 10 forward passes (`gen_1.jsonl`, which ran `original` on `dev_512.json` and got 66/512 = 12.9% accuracy).
# We have 9 forward passes left!
# Wait: what are the most informative forward passes we can run?
# Let's think:
# 1. We can run a TEACHER-FORCED pass on `original` with `hidden_states` and `mlp_act` returned!
#    Wait: if we have the actual `hidden_states` (after every layer 0..36) and `mlp_act` (the exact 12,288-dim SwiGLU activations input to `down_proj` at every layer 0..35!) on practice problems (both with `"gold"` completions and with `"derivation-first"` completions or prompt-only!),
#    then IN PYTHON (without using extra forward passes!) we can compute the EXACT linear/nonlinear activation of EVERY tensor in EVERY layer on REAL model hidden states and REAL `mlp_act`s!
#    Wait: let's check what `teacher_forced` returns!
#    From the instructions:
#    `{"type": "teacher_forced", "model": "original" or "edited", "texts": [...] and/or "chats": [...] and/or "items": [{"id": "<practice id>", "completion": "gold" or "<any assistant text>"}, ...], "return": {"token_logprobs": true, "topk": k (at most 50), "hidden_states": [layers 0..36], "mlp_act": [layers 0..35], "pool": "mean" (default), "last" or "all" (per token, at most 16 texts)}}`
#    HOLD ON! Look at `"pool": "last"` vs `"pool": "all"`!
#    - With `"pool": "all"`, we can pass up to 16 texts and get the exact per-token `hidden_states` [16, T, 4096] for ALL layers 0..36 AND the exact per-token `mlp_act` [16, T, 12288] for ALL layers 0..35, PLUS `token_logprobs` and `topk`!
#    - OR with `"pool": "last"`, we can pass up to 1,024 texts (e.g., prompts at specific token positions: right before the first assistant token `{`, right after `{"`, right before the status value, right before the answer value, right before missing fact `null`, etc.!) and get the exact `last` token `hidden_states` and `mlp_act` across hundreds of examples!
#
# Wait: before deciding whether we even need a teacher-forced pass or if we should test an edit first with a `sweep` or `generate` pass, let's check what we can already deduce from the weights and `ZOO_INFO`!
# Let's inspect ALL 13 adapters in the zoo and see how they differ!
# Look at the adapter names and descriptions in `ZOO_INFO`:
# 1. `v2_random`, `v2_random_s1`, `v2_random_s2`: SFT on worked JSON responses (derivation-first), uniform views, 3 seeds.
# 2. `v2_mined`, `v2_mined_s1`, `v2_mined_s2`: SFT on worked JSON responses (derivation-first), weighted toward base model's own verified errors, 3 seeds.
# 3. `v2_translated`: base view ONLY (no paraphrase/distractor/boundary/counterfactual views!).
# 4. `v2_no_counterfactual`: like random, but WITHOUT counterfactual views!
# 5. `v3_random`, `v3_mined`: status-diverse training data (many more `needs_clarification` / `infeasible` / `unbounded` rows) on top of v2 recipe!
# 6. `v4c_8b_s1`, `v4c_8b_s2`, `v4c_8b_s3`: mixture: 50% task JSON rows (mined curriculum), 25% the same solved problems written as prose, 25% verified multilingual GSM8K solutions (from a larger teacher); 3 seeds!

# Let's compare these adapter families across all 252 tensors!
# Specifically:
# - Which tensors have the highest cross-seed and cross-family consensus (cosine similarity between v2_mined, v3_mined, and v4c_8b)?
# - Where do `v3` (status-diverse) and `v2_translated` (no boundary/distractor/counterfactual) differ? (That tells us which tensors handle `boundary` / `status` / `null`!)
# - Where do `v2/v3` (100% task JSON) and `v4c` (50% task JSON + 50% prose/GSM8K) agree vs differ?
# Let's write a script to compute the exact tensor-by-tensor norms and cosine similarities across these groups!

w_v2_rand = {'v2_random': 1/3, 'v2_random_s1': 1/3, 'v2_random_s2': 1/3}
w_v2_mine = {'v2_mined': 1/3, 'v2_mined_s1': 1/3, 'v2_mined_s2': 1/3}
w_v3 = {'v3_mined': 0.5, 'v3_random': 0.5}
w_v4c = {'v4c_8b_s1': 1/3, 'v4c_8b_s2': 1/3, 'v4c_8b_s3': 1/3}
w_trans = {'v2_translated': 1.0}

def fast_frob_and_top1(w_dict, name):
    U, S, Vh = fast_svd_ensemble(w_dict, name)
    return torch.norm(S).item(), S[0].item(), U[:, 0], Vh[0, :]

rows_comp = []
for name in adapter_tensors(ADAPTERS[0]):
    parts = name.split('.')
    L = int(parts[2])
    mod = '.'.join(parts[3:5])
    f_v2m, s1_v2m, u_v2m, v_v2m = fast_frob_and_top1(w_v2_mine, name)
    f_v3, s1_v3, u_v3, v_v3 = fast_frob_and_top1(w_v3, name)
    f_v4c, s1_v4c, u_v4c, v_v4c = fast_frob_and_top1(w_v4c, name)
    # Check alignment of top-1 rank-1 matrix between v3 and v4c:
    # Inner product of rank-1 matrices (u1 v1^T) and (u2 v2^T) is (u1.u2)*(v1.v2)
    r1_sim_3_4 = (torch.dot(u_v3, u_v4c) * torch.dot(v_v3, v_v4c)).item()
    r1_sim_2_3 = (torch.dot(u_v2m, u_v3) * torch.dot(v_v2m, v_v3)).item()
    rows_comp.append({
        'name': name, 'L': L, 'mod': mod,
        'f_v2m': f_v2m, 'f_v3': f_v3, 'f_v4c': f_v4c,
        's1_v3': s1_v3, 's1_v4c': s1_v4c,
        'sim_2_3': abs(r1_sim_2_3), 'sim_3_4': abs(r1_sim_3_4),
        'cons_s1': math.sqrt(s1_v3 * s1_v4c * abs(r1_sim_3_4))
    })

df_comp = pd.DataFrame(rows_comp)
print("Top 25 tensors by consensus top-1 singular value (cons_s1 = sqrt(s1_v3 * s1_v4c * sim_3_4)):")
print(df_comp.sort_values('cons_s1', ascending=False).head(25).to_string(index=False))
```