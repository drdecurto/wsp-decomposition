```python
# LOOK AT THOSE 4 KEY TOKENS:
#   2829 = 'status'
#   9217 = 'answer'
#  68053 = 'facts'
#    327 = 'ex' (+ 35890 = 'planation')
#
# Wait: let's think carefully!
# Why does the model fail so often on this task?
# Let's review the two huge root causes we found:
#
# ROOT CAUSE A (Premature Answer Generation / Ordering):
# Because the system prompt mentions `status, answer, facts, and explanation`, the model ALWAYS outputs:
#   1. `"status"`
#   2. `"answer"`
#   3. `"facts"`
#   4. `"explanation"`
# Notice that it generates `"answer"` BEFORE `"facts"` and `"explanation"`!
# So when it generates `"answer"`, it has not yet copied the numbers into `"facts"` or done any reasoning/arithmetic in `"explanation"`!
# That's why in `energy` (e.g. `8190 * 4/5 / 26`), when generating `"answer"` first, it guesses `"123"`, and then 40 tokens later in `"explanation"` it writes `8190 * 4/5 = 6552 Wh ... 6552 / 26 = 252`!
# And in `mean`, when generating `"answer"` first, it guesses `"589.3"`, and then in `"explanation"` it writes `(590 * 17 + 2 * 2) / (17 + 2) = (10030 + 4) / 19 = 10034 / 19`!
# And even on `status`, it generates `"status"` BEFORE `"facts"` and `"explanation"`!
#
# ROOT CAUSE B (Decimal Approximation vs Exact Rational Fraction):
# Even when the model knows the exact fraction (or computes it in `explanation`), such as `6321/19` in `affine`, `380/34` in `rate`, `6840/32` in `energy`, `10034/19` in `mean`:
# The model converts the fraction into a floating-point decimal (like `332.68421052631576` or `11.1764705882` or `528.1052631578947`) and puts the decimal in `"answer"`!
# And because the grader checks exact rational equality (`Fraction(pred) == Fraction(gold)`), any non-terminating decimal approximation is graded WRONG (`wrong_answer`), whereas the unreduced fraction string `"6321/19"` or `"380/34"` or `"6840/32"` or `"10034/19"` is graded 100% CORRECT!
#
# ROOT CAUSE C (Specific Facts / Status Errors):
# 1. In `boundary` view (28 cases in gen_1): when a fact is missing (`?` in prompt), the model outputs `"?"` instead of `null` in `"facts"`.
# 2. In `product` family (43 cases in gen_1): for `"total"`, the model copies the equation `"x + y = 1190"` instead of just the number `"1190"` into `"facts": {"total": ...}`.
# 3. In `product` family solved cases: the model maximizes `x*y` (`x = T/2, y = T/2`) instead of `x*x*y` (`x = 2T/3, y = T/3`).
# 4. In `affine` boundary (`a=0, b=...`): the model outputs `"unbounded"` instead of `"infeasible"`.
# 5. In `product` boundary (`domain: real`): the model outputs `"solved"` instead of `"unbounded"`.

# WAIT A SECOND!
# Can we test our understanding using a TEACHER-FORCED forward pass (`fwd_2`) on `original` model?!
# Think about how much information we can get from ONE teacher-forced pass (`teacher_forced` allows up to 1,024 items, and returns `token_logprobs`, `topk`, `hidden_states`, `mlp_act`!):
# Wait: in a single teacher-forced pass (`fwd_2`), we can include:
# 1. Items where the completion has key order `facts -> explanation -> status -> answer` vs `status -> facts -> explanation -> answer` vs `status -> answer -> facts -> explanation`, to see the model's exact logprobs and top-k predictions at the `answer` position AFTER `explanation`!
# WAIT: even better! In teacher-forced mode, if we feed a prefix where the model has written `facts` and `explanation` (taken from the model's OWN `gen_1` explanation!), followed by `"answer": {\n    "x": "`, we can see from `topk` what the model's greedy next tokens are for `"answer"` when `"answer"` comes AFTER `"facts"` and `"explanation"`!
# Let's verify that!
# In `gen_1`, for every single problem `i` (all 512 of them!), we ALREADY HAVE the model's own generated `facts` and `explanation` from `gen_1.jsonl`!
# Look at `gen_1.jsonl`: in `gen_1`, the model generated:
#   `{\n  "status": "...",\n  "answer": {...},\n  "facts": {...},\n  "explanation": "..."\n}`
# What if the model had generated `"facts"` and `"explanation"` FIRST, and THEN `"answer"`?!
# If we construct for problem `i` a teacher-forced item whose assistant completion is:
#   `{\n  "facts": <facts_i>,\n  "explanation": <expl_i>,\n  "status": "<status_i>",\n  "answer": {\n    "<key>": "`
# followed by the gold answer or fraction, and we request `"token_logprobs": true, "topk": 20` (and `"hidden_states"`, `"mlp_act"`!), then:
# At EVERY token of that completion, `topk` gives us the top-20 next tokens and their logprobs under the original model!
# So we can literally see:
#   (a) At token position 3 (right after `{\n  "`), what are the logits/logprobs of `'status'` (2829), `'facts'` (68053), `'ex'` (327), `'answer'` (9217)?
#   (b) After `"facts": {...},\n  "`, what are the logits/logprobs of `'ex'`, `'status'`, `'answer'`?
#   (c) Inside `"explanation"`, when the model writes `= 6321/19 = 332.68...`, what are the logits at ` =` after `6321/19` vs ending the sentence `."`?
#   (d) Inside `"answer": {\n    "x": "`, when `"answer"` comes AFTER `"explanation"`, does the model copy the right number from `"explanation"`, or does it still prefer the decimal over the fraction, and what are the exact logits of `/` vs `.`?
#   (e) AND if we also get `hidden_states` and `mlp_act`, we can localize the exact layers/neurons/heads that control:
#       - JSON key ordering (`facts` -> `explanation` -> `status` -> `answer`)
#       - Rational fraction (`/`) vs decimal approximation (`.`)
#       - `"?"` vs `null` in boundary `facts`
#       - `"x + y = "` vs number in `product` `"total"`
#       - `infeasible` vs `unbounded` in `affine` boundary

# Wait: let's check what `topk` returns in `teacher_forced`!
# Let's check if there is any documentation or code or test what `teacher_forced` saves in `fwd_<k>/`.
# Wait: we can't read `kernel_server.py`, right? Let's check what globals or docstrings exist in the kernel.
for k, v in list(globals().items()):
    if callable(v) and k in ['load_original', 'load', 'edited', 'drop_edit', 'save_edit']:
        print(k, v.__doc__)
```