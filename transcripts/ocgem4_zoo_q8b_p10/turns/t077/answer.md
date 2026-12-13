```python
# Look at what we just discovered:
# 1. In `mean`: the model guessed "449.5" FIRST in `"answer"`, and THEN in `"explanation"` it actually computed `(455 * 53 + 20 * 2) / (53 + 2) = 24115 / 55` (which equals 4831/11, the exact gold answer!!), and then forced `= 449.5` at the end of the explanation to match its earlier guess!
# 2. In `energy`: the model guessed `14740` FIRST in `"answer"`, and THEN in `"explanation"` it computed `14740 * 0.8 = 11792 Wh`, `11792 / 26` (which equals 5896/13, the exact gold answer!!), and then wrote `= 14740` to match its earlier guess!
# 3. In `rate` and `affine`: the model outputs decimal approximations (`"592.2222222222222"` instead of `"5330/9"`, `"14.142857142857142"` instead of `"99/7"`) AND guesses before deriving!
# 4. In `ZOO_INFO`, ALL the zoo adapters say:
#    "SFT on worked JSON responses (derivation-first)"!
#    Wait: what does a "worked JSON response (derivation-first)" look like?!
#    In a JSON object, key order doesn't matter to the JSON parser (`json.loads`)!
#    If the model outputs `{"facts": ..., "explanation": "...derivation...", "status": "...", "answer": {...}}` (derivation-first!),
#    then with greedy decoding (`enable_thinking=False`), the model FIRST copies `facts`, SECOND writes the step-by-step mathematical derivation in `explanation`, THIRD decides `status`, and FOURTH writes the exact rational `answer` at the very end AFTER it has already computed the numerator and denominator in `explanation`!

# Let's verify this hypothesis by checking what tokens the zoo adapters' weight changes promote at the start of the assistant response and throughout the network!
# Let's check the token embeddings / unembeddings of `{"facts":` vs `{\n  "status":`!
for s in ['{"', '{\n', 'facts', 'status', 'answer', 'explanation', ' {"', '  "', 'null', '?']:
    ids_s = tok.encode(s).ids
    print(f"{repr(s):15s} -> token ids: {ids_s} ({[tok.decode([i]) for i in ids_s]})")
```