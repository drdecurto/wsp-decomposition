```python
# Hypothesis: Look at Python run 28:
# 1) In layers 14-31, `cos(yu, yd)` is +0.40 to +0.63! That means `up_proj` and `down_proj` push the residual stream in the SAME direction `yd` (`Ud[:, 0]`), whereas `gate_proj` in layers 29, 30, 31, 34, 35 has `cos(yg, yd)` near 0 (0.02 to -0.12), meaning `gate_proj` in layers 29-35 is doing an ORTHOGONAL gating operation (specifically where `v3_mined` vs `v2_mined` and `v2_random` vs `v2_translated` differed most in Python run 15!).
# 2) Even more importantly: can we Fold/Absorb `Delta_up` (or `Delta_gate`) INTO `Delta_down`, or vice versa, so a SINGLE edited tensor per layer (`down_proj` or `gate_proj`) carries the combined effect of multiple LoRA matrices in that layer?!
# WAIT A SECOND!
# Think about that!
# Suppose in layer L, on real hidden states `h_t` (which we can get from a teacher-forced pass!), the unedited MLP computes:
#   `act_orig(x_t) = silu(W_gate x_t) * (W_up x_t)`
#   `y_orig(x_t) = W_down @ act_orig(x_t)`
# And the full LoRA-adapted MLP in layer L (with `Delta_gate`, `Delta_up`, `Delta_down`) computes:
#   `act_lora(x_t) = silu((W_gate + Delta_gate) x_t) * ((W_up + Delta_up) x_t)`
#   `y_lora(x_t) = (W_down + Delta_down) @ act_lora(x_t)`
# Notice that `Delta_y(x_t) = y_lora(x_t) - y_orig(x_t)` is a vector in R^{4096} for each token `t`, and `act_orig(x_t)` is in R^{12288}!
# If we only edit `W_down` in layer L (`W_down -> W_down + Delta_down_effective`), can a low-rank `Delta_down_effective` reproduce not only `Delta_down @ act_orig(x_t)` BUT ALSO the portion of `W_down @ (act_lora(x_t) - act_orig(x_t))` that is linear in `act_orig(x_t)`?!
# Even better: without even needing activations yet, look at first-order Taylor expansion:
# `act_lora(x) - act_orig(x) \approx diag(silu(W_gate x)) Delta_up x + diag(silu'(W_gate x) * W_up x) Delta_gate x`.
#
# Wait: before doing any complex folding, let's first test our clean consensus edits and see what the original model's actual failure modes are on `dev_512`!
# Remember rule 1 of HOW TO WORK:
# "1. Diagnose first. Look at how the model fails on practice problems (generation summary failure counts; read some failing texts). Go after the largest category you can explain."
# And remember: in Pass 1, if we run `{"type": "generate", "model": "both", "problems_file": "runs/ocgem4_zoo_q8b_p10/work/dev_512.json"}`, we get:
# - The full 512-problem baseline diagnosis of `original` (`gen_1_original.jsonl`)
# - PLUS a 512-problem test of our initial 8-tensor edit (`gen_1_edited.jsonl`)!
#
# Let's carefully choose the 8 tensors and strength for Pass 1's `edited` model so that Pass 1 is maximally informative!
# Which 8 tensors have the strongest, most consistent task signal across the zoo?
# Look at our findings so far:
# 1. Late-layer MLP & Attention writers & gates:
#    - `model.layers.35.mlp.down_proj.weight` (highest cs_all=0.288 among all 252 tensors! Directly formats JSON tokens `","`, `status`, `\n`, `:`)
#    - `model.layers.35.mlp.gate_proj.weight` (highest consensus norm=0.876 across all 252 tensors!)
#    - `model.layers.34.mlp.down_proj.weight` (cs_all=0.257, top writer in L34)
#    - `model.layers.31.mlp.down_proj.weight` (2nd highest cs_all=0.284 among all 252 tensors!)
#    - `model.layers.30.mlp.gate_proj.weight` (#1 in diff_v3_v2 and #1 in diff_views, 2nd highest consensus norm=0.812!)
#    - `model.layers.30.self_attn.o_proj.weight` (#1 attention tensor in cs_all=0.250 and consensus norm=0.457!)
#    - `model.layers.29.mlp.gate_proj.weight` (#2 in diff_v3_v2 and #2 in diff_views, 3rd highest consensus norm=0.788!)
#    - `model.layers.17.mlp.down_proj.weight` (#1 mid-layer tensor in cs_all=0.271!)
#
# Wait: what strength (scaling factor `alpha`) should we use when applying only 8 tensors out of 252 from the consensus ensemble?
# Let's check! In Python run 20, we saw that the consensus ensemble `ens_weights` has Frobenius norm ~0.66x of a single adapter (because averaging 4 orthogonal LoRA seeds attenuates the non-shared components by 1/2 and the shared component by ~0.68).
# Furthermore, we are only applying 8 tensors out of 252!
# If we set the saved edit for Pass 1 at `alpha = 2.5` times the rank-8 consensus delta (so each of the 8 tensors has Frobenius norm ~ `2.5 * 0.67 = 1.67x` of a single adapter's delta on that tensor, which is still only ~0.7% of `||W_orig||_F`!), let's check the exact norms and relative sizes of those 8 tensors!
import torch

candidate_8 = [
    "model.layers.17.mlp.down_proj.weight",
    "model.layers.29.mlp.gate_proj.weight",
    "model.layers.30.mlp.gate_proj.weight",
    "model.layers.30.self_attn.o_proj.weight",
    "model.layers.31.mlp.down_proj.weight",
    "model.layers.34.mlp.down_proj.weight",
    "model.layers.35.mlp.gate_proj.weight",
    "model.layers.35.mlp.down_proj.weight",
]

# Wait: what if we compare `ens_weights` vs an ensemble weighted more heavily toward `v3_mined` (status-diverse) and `v4c` (curriculum + prose + GSM8K)?
# Let's check the descriptions of the 13 adapters again!
# v2_mined, v2_mined_s1, v2_mined_s2: SFT on worked JSON responses (derivation-first), weighted toward base model's own verified errors.
# v3_mined, v3_random: status-diverse training data (many more needs_clarification / infeasible / unbounded rows) on top of the v2 recipe!
# v4c_8b_s1, s2, s3: 50% task JSON rows (mined curriculum), 25% same solved problems as prose, 25% verified multilingual GSM8K solutions.
# Notice that on our benchmark:
# - Every response MUST be strict JSON (whereas v4c was trained 50% on prose/GSM8K non-JSON responses!).
# - Wait: let's check whether v4c's late-layer `down_proj` pushes prose tokens or JSON tokens compared to `v3_mined` and `v2_mined`!
lm_head = load_original("lm_head.weight").float()
final_norm = load_original("model.norm.weight").float()
lm_head_scaled = lm_head * final_norm.unsqueeze(0)

for a_name in ['v2_mined', 'v3_mined', 'v4c_8b_s1']:
    U, S, Vh = consensus_svd("model.layers.35.mlp.down_proj.weight", {a_name: 1.0})
    u0 = U[:, 0]
    # Ensure consistent sign with ens
    logits = lm_head_scaled @ u0
    top_p = [repr(tok.decode([i])) for i in torch.topk(logits, 6).indices.tolist()]
    top_n = [repr(tok.decode([i])) for i in torch.topk(-logits, 6).indices.tolist()]
    print(f"{a_name:12s} L35 down_proj S[:4]={S[:4].numpy().round(3)} | +: {', '.join(top_p)} | -: {', '.join(top_n)}")
```