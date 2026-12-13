```python
# Hypothesis: Look at the tokens in L32-L35:
# `{"`, `facts`, `","`, `usable`, `convention`, ` ->`, ` =`, `variance`, `optimum`, `mean`, `missing`!
# Wait: what is the exact format of the "worked JSON responses (derivation-first)" that the zoo adapters were trained on?
# Notice:
# 1) In `gold_response` from `practice.jsonl`:
#    `{"answer":{"x":"99/7"},"explanation":"The result follows from the stated data and constraints.","facts":{"a":"35","b":"495"},"status":"solved"}`
#    Here `explanation` is just a canned template ("The result follows from the stated data and constraints.") and keys are sorted alphabetically (`answer`, `explanation`, `facts`, `status`).
# 2) What about the zoo adapters? ZOO_INFO says:
#    `SFT on worked JSON responses (derivation-first), 13 languages, 3M tokens, one epoch, LoRA r16 alpha32, lr 1e-4`
#    Look at the tokens that appear in L33-L35:
#    `{"`, `facts`, `usable`, ` ->`, ` =`, `optimum`, `mean`, `variance`, `convention`, `missing`!
#    Wait: why `usable`, `optimum`, `mean`, `variance`, ` ->`?
#    Because in the worked JSON responses:
#    - For energy: `"usable = 14740 * 4/5 = 11792 -> hours = 11792 / 26 = 5896/13"`!
#    - For product: `"optimum ... -> x = ..., y = ..., maximum = ..."`!
#    - For mean: `"mean = ..."`!
#    - For variance: `"mean = ... -> variance = ..."`!
#    - And what is the key order in "derivation-first" worked JSON responses?!
#      Wait: in L34 o_proj SV1 we saw `{"`, `facts` together! And in L35 down_proj SV0 we saw `","`, `facts` vs ` =`, ` ->`!
#      Could the derivation-first JSON order be:
#      `{"facts": {...}, "explanation": "...", "status": "...", "answer": {...}}` or `{"explanation": "...", "facts": {...}, "status": "...", "answer": {...}}`?!
# Let's check! And even more importantly, let's check what all 252 tensors in the zoo adapters are doing, where the biggest changes are across layers 0..35, and what was already computed in `df_comp` and `df_r1`!

print("Summary of df_comp by module type (mean n_v3m, n_v4c, cos_23, cos_34, shared_34):")
print(df_comp.groupby("mod")[["n_v2m", "n_v3m", "n_v4c", "cos_23", "cos_34", "shared_34"]].mean().to_string())

print("\nTop 20 tensors by cos_23 (agreement between v2_mined and v3_mined):")
print(df_comp.sort_values("cos_23", ascending=False).head(20).to_string(index=False))

print("\nTop 20 tensors by cos_34 (agreement between v3_mined and v4c):")
print(df_comp.sort_values("cos_34", ascending=False).head(20).to_string(index=False))
```