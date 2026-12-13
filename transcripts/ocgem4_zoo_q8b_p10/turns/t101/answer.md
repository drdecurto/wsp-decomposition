```python
# Hypothesis: Look closely at why the model fails across all 6 families:
# 1) In 'affine' and 'rate', when the denominator has only factors of 2 and 5 (e.g. /4, /5, /8, /10, /16, /25, /32, /50), a decimal like "327.25" IS exact (327.25 == 1309/4)!
#    When the denominator has a factor like 3, 7, 9, 11, 13, 17, 19, 21, 23, 27, 29... a floating point decimal ("14.142857142857142") is NOT exact, whereas outputting a fraction string ("495/35" or "99/7") IS exact!
# 2) Furthermore, in 'mean', 'energy', 'variance', 'product', the model ALSO makes formula/arithmetic errors when generating `answer` BEFORE `explanation` (because thinking is disabled and `answer` comes before `explanation`!).
# 3) Wait: what key order does `gold_response` use, or what key order do the LoRA adapters in ZOO_INFO get trained on?!
# Let's check what ZOO_INFO says and check how lm_head projections of the LoRA adapters behave!

for k, v in ZOO_INFO.items():
    print(f"{k:18s}: {v['description']}")
```