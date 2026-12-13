```python
# Hypothesis: Look at the examples in Run 23 & 24!
# Every single time the model outputs an unreduced fraction `"b/a"` in `affine` (like `"20380/42"`, `"6321/19"`, `"14577/22"`, `"38703/13"`, `"10758/11"`, `"56667/45"`, `"64898/43"`, `"6322/19"`, `"64899/43"`) or `"distance_km/duration_h"` in `rate` (like `"6500/17"`, `"380/34"`, `"280/22"`), it gets `correct=True`!
# Wait: why did it output `"6321/19"` in `affine | en | base`, whereas in `affine | de | base` on the EXACT SAME problem (`a=19, b=6321`), it output `"332.68421052631576"`?!
# Let's compare `affine | en | base` vs `affine | de | base`!
# In `affine | en | base`:
# `"answer": { "x": "6321/19" }` -> first token of the value after `"x": "` is `'6'` (the first digit of `b = 6321`!), followed by `'3'`, `'2'`, `'1'`, `'/'`, `'1'`, `'9'`!
# In `affine | de | base`:
# `"answer": { "x": "332.68421052631576" }` -> first token of the value after `"x": "` is `'3'` (the first digit of `6321 / 19 = 332.68...`!), followed by `'3'`, `'2'`, `'.'`, ...!
#
# WAIT A SECOND!
# Why did the model start with `'6'` (copying `6321` to form the fraction `"6321/19"`) in `en` and `zh-cn`, whereas in `de`, `eu`, `fr`, `es` it started with `'3'` (dividing `6321` by `19` in its head to write `"332.68..."`)?!
# And what if `"explanation"` is generated BEFORE `"answer"`?
# Let's check! In `affine | de | base`, when the model generated `"explanation"`, what did it write in `"explanation"`?
# Look back at Run 7:
# `"explanation": "Die Gleichung a*x = b wird gelöst, indem x = b/a berechnet wird. Mit a = 19 und b = 6321 ergibt sich x = 6321/19 = 332.68421052631576."`
# Look at what it wrote in `"explanation"`:
# `x = 6321/19 = 332.68421052631576.`!
# And in `affine | fr | base`:
# `"explanation": "L'équation a*x = b est résolue en divisant b par a, ce qui donne x = b/a = 56667/45 = 1260.3777777777778."`
# And in `affine | es | paraphrase`:
# `"explanation": "... x = b / a = 62931 / 23 = 2736.13."`
# And in `energy | de | base`:
# `"explanation": "... 2360 * 4/5 = 1888 Wh ... 1888 / 25 = 75.52 h."`
# And in `energy | en | base`:
# `"explanation": "... 9900 * 4/5 = 7920 Wh. Dividing this by the constant load of 17 W gives 7920 / 17 = 465.8823529411765 hours."`
# And in `mean | ca | base`:
# `"explanation": "... (590 * 17 + 2 * 2) / (17 + 2) = (10030 + 4) / 19 = 10034 / 19 = 528.1052631578947."`
# And in `mean | de | base`:
# `"explanation": "... (1705 * 54 + 49 * 2) / (54 + 2) = 91970 / 56 = 1697.5."`
#
# STOP AND LOOK AT THOSE 7 SENTENCES!
# In ALL 7 of those sentences, the model writes the exact fraction `N / D` (or `N/D`), and THEN it writes ` = <decimal>` (with a decimal point `.`)!
# AND why did it write ` = <decimal>` in `"explanation"` in the first place?
# Partly because it had ALREADY written `<decimal>` in `"answer"` at the start of the JSON, AND partly because it has a habit of converting fractions to decimals (`1260.3777...`) instead of stopping at the exact rational fraction `56667/45`!
#
# Wait: let's test what happens if we do a Teacher-Forced forward pass (Pass 2 of 10) AND/OR check how the model behaves when:
# 1) The JSON keys are ordered:
#    `"facts"` -> `"explanation"` -> `"status"` -> `"answer"`
#    (so the model extracts `"facts"`, then writes `"explanation"` with the step-by-step arithmetic BEFORE emitting `"status"` and `"answer"`!)
# 2) Inside `"answer"` (and `"explanation"`), the model is steered TOWARD exact rational fractions (`/` token `14`) and AWAY from decimal points (`.` token `13`)!
#
# Wait: can we check BOTH of these hypotheses using a Teacher-Forced pass (Pass 2 of 10), OR even better, what can we measure in a single Teacher-Forced pass (up to 1,024 texts!) that will give us:
# (a) The exact hidden states (`hidden_states`) and MLP activations (`mlp_act`) at the key decision positions across layers, so we can localize and compute surgical weight edits for:
#     1. Reordering JSON keys at the 4 key-start positions (`{\n  "`, after `facts`, after `explanation`, after `status`) so the model emits `facts` -> `explanation` -> `status` -> `answer`!
#     2. Suppressing decimal conversion (`.` token `13`) and promoting fraction slash (`/` token `14`) when writing numerical answers and explanations!
#     3. Emitting `: null` (`845`) instead of `: "?"` (`27244`) on missing facts (`?`)!
#     4. Emitting the number `<total>` instead of `x + y = <total>` after `"total": "` in `product`!
#     5. Improving `status` classification (`infeasible` when `a=0` in `affine`, `unbounded` when `domain=real` in `product`, `needs_clarification` when `?` in `mean`/`variance`) and `product`/`variance`/`mean`/`energy` step-by-step calculation in `"explanation"`!
#
# HOLD ON! Before we design Pass 2 (teacher-forced), let's think carefully:
# If we change the weights so the model generates `"facts"` first, `"explanation"` second, `"status"` third, and `"answer"` fourth:
# Wait—how does the unedited model behave if it starts with `{\n  "facts": ..., \n  "explanation": ...`?
# Does the model naturally close `"facts"`, then emit `"explanation"`, then emit `"status"`, then emit `"answer"`, and close `}` cleanly?
# Let's check! In a teacher-forced pass (`Pass 2`), we can feed prefixes/completions with `facts` -> `explanation` -> `status` -> `answer` AND we can check the model's next-token top-k predictions (`topk: 50`, `token_logprobs: true`) at EVERY token position of those completions!
#
# Wait: read that again!
# In a teacher-forced pass (`"type": "teacher_forced"`):
# `"return": {"token_logprobs": true, "topk": 50, "hidden_states": [...], "mlp_act": [...], "pool": ...}`
# Wait: does `"topk": 50` return the top-50 predicted tokens and their logprobs at EVERY token position of every text, even when `pool` is `"mean"` or `"last"`?!
# Let's check how `teacher_forced` works or check if there is any documentation/code in the environment, or test our understanding!
# Wait: rule (b) says "running the model other than through the forward-pass tool: do not implement or simulate the network's computation on any input in the kernel".
# And the prompt says:
# `{"type": "teacher_forced", "model": "original" or "edited", "texts": ["raw text", ...] and/or "chats": [[{"role": ..., "content": ...}, ...], ...] and/or "items": [{"id": "<practice id>", "completion": "gold" or "<any assistant text>"}, ...] (the problem's prompt under the evaluation chat template followed by that completion), "return": {"token_logprobs": true, "topk": k (at most 50), "hidden_states": [layers 0..36], "mlp_act": [layers 0..35], "pool": "mean" (default), "last" or "all" (per token, at most 16 texts)}}`
# `hidden_states[l] is the residual stream after layer l (0 = embeddings); mlp_act[l] is the input of layer l's MLP down_proj (the SwiGLU activations). Results are .npy files with meta.json in runs/ocgem4_q8b_p10/work/fwd_<k>/ (token_logprobs[i, t] = log p(token t+1 | tokens <= t), right-padded with NaN).`

# Let's check what we can inspect in the model weights right now in Python (0 forward passes used!) before we run Pass 2!
# In Python, we have `load(name)` which loads any weight tensor of Qwen3-8B in float32 on CPU!
# Let's inspect the shapes and properties of key tensors in Qwen3-8B first.
import torch
lm_head = load("lm_head.weight")
embed = load("model.embed_tokens.weight")
norm_w = load("model.norm.weight")
print("lm_head:", lm_head.shape, lm_head.dtype)
print("embed:", embed.shape, embed.dtype)
print("norm_w:", norm_w.shape, norm_w.dtype, "mean:", norm_w.mean().item(), "min/max:", norm_w.min().item(), norm_w.max().item())
```