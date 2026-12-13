```python
# Hypothesis: We have a teacher_forced tool AND we have generation/sweep tools!
# Wait: before using a forward pass, let's understand EVERYTHING we can from the weights and from gen_1.jsonl!
# Why did we look at the zoo adapters? Because the zoo adapters are 13 LoRA fine-tunes trained on:
# - v2_random, s1, s2: "SFT on worked JSON responses (derivation-first), 13 languages, 3M tokens, one epoch, LoRA r16 alpha32, lr 1e-4; training rows sampled uniformly over the views"
# - v2_mined, s1, s2: "...weighted toward the base model's own verified errors"
# - v2_translated: "...training rows from the base view only (no paraphrase/distractor/boundary/counterfactual views)"
# - v2_no_counterfactual: "...without the counterfactual views"
# - v3_random, v3_mined: "status-diverse training data (many more needs_clarification / infeasible / unbounded rows) on top of the v2 recipe"
# - v4c_8b_s1, s2, s3: "mixture: 50% task JSON rows (mined curriculum), 25% the same solved problems written as prose, 25% verified multilingual GSM8K solutions"
#
# Wait: we can only edit at most 8 tensors!
# Let's check: in a LoRA adapter, 252 tensors are modified (36 layers x 7 modules: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj).
# When we can only edit at most 8 tensors, WHICH 8 tensors (and what changes to them) carry the causal effect of the fine-tunes, OR can we fold/combine changes across modules within a layer, or pick the 8 tensors that have the largest causal impact?
# WAIT A MINUTE!
# Can changes to one module in a layer be absorbed/approximated by another module, OR which modules in the transformer actually drive the behavioral shifts?
# Let's check!
# First, what ARE the behavioral shifts between the original model and the fine-tuned models?
# Let's list what goes wrong in `gen_1.jsonl` (original model, 12.9% accuracy, 66/512):
# 1. Look at the key order and explanation in `gen_1.jsonl`:
#    In `gen_1.jsonl`, the base model ALWAYS generates:
#    `{\n  "status": "solved",\n  "answer": {\n    "mean": "449.5"\n  },\n  "facts": ...,\n  "explanation": ...}`
#    Because `enable_thinking=False`, the model generates `"status"` on token 5 and `"answer"` on token 12, BEFORE it ever writes `"facts"` or `"explanation"`!
#    Wait: what if the model generates `"explanation"` (or `"facts"` then `"explanation"`) FIRST, or what if the model outputs exact fractions in `"answer"`?
#    Wait: DOES the SFT model change the key order of the JSON output, OR does it keep a fixed key order and write a worked derivation in `"explanation"` BEFORE `"answer"`?
#    Look at the wording in `ZOO_INFO`:
#    `"SFT on worked JSON responses (derivation-first)"`!
#    Why does it say `"worked JSON responses (derivation-first)"`?!
#    Compare:
#    - In `practice.jsonl`, `gold_response` has keys in alphabetical order (`answer`, `explanation`, `facts`, `status`) and `explanation` is just a canned template sentence: `"The result follows from the stated data and constraints."` (NOT a worked derivation!).
#    - In the base model's output (`gen_1.jsonl`), the keys are in the system prompt's order (`status`, `answer`, `facts`, `explanation`), where `explanation` IS a worked derivation, Strategy-wise, EXCEPT `explanation` is at the END of the JSON, AFTER `status` and `answer` have already been emitted!
#    - What is a `"worked JSON response (derivation-first)"`?!
#      It is a JSON response where the worked derivation (`explanation`, or `facts` + `explanation`) comes FIRST in the JSON object (before `status` and `answer`, or before `answer`), so that during greedy decoding with `enable_thinking=False`, the model writes the worked derivation BEFORE emitting the final `answer` (and `status`)!
#
# HOLD ON! Let's check if we can verify the EXACT token sequence of `"worked JSON responses (derivation-first)"` directly from the weights of the LoRA adapters!
# How?
# When a model is fine-tuned with SFT on 3M tokens of JSON responses that all start with the exact same JSON prefix after `<|im_start|>assistant\n<think>\n\n</think>\n\n`, the late-layer MLP and Attention weights strongly memorize the transition probabilities of the JSON template!
# Let's check what tokens the LoRA adapters predict at the start of the assistant turn and after each JSON delimiter!

# Wait: earlier we saw in L35 `W_down @ d_up`:
# `+['facts', ' facts', ' Facts', 'usable']` and in L34 `W_down @ d_up`: `+['facts': 0.4, '{"': 0.39]` and in L35 `mlp.down_proj`: `+['","': 0.5, 'facts': 0.4, '{"': 0.09]`!
# Let's check ALL 4 JSON keys (`status`, `answer`, `facts`, `explanation`) and delimiters (`{"`, `{\n`, `":`, `":{"`, `,"`) across ALL layers' `down_proj` and `o_proj` and `W_down @ d_up`!

keys_to_check = {
    '{"': 4913,
    '{\n': 515,
    'facts': 68053,
    'ex': 327,
    'planation': 35890,
    'status': 2829,
    'answer': 9217,
    '":{"': 22317,
    '","': 2198,
    '":': 788,
    'solved': 82,
    'needs': 55245,
    'usable': tok.encode("usable").ids[0],
    ' ->': tok.encode(" ->").ids[0],
}
print("Checked token IDs:", keys_to_check)
```