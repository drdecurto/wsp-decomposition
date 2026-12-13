```python
# Hypothesis: We have a teacher_forced tool in the forward-pass budget, OR we can test our top 8 tensor edit directly with a sweep or generation pass!
# Wait: before spending a forward pass, let's carefully analyze what happens inside the network and what the 13 adapters in the zoo actually change!
# Let's check why the adapters were trained on "worked JSON responses (derivation-first)".
# Wait: what does a "worked JSON response (derivation-first)" look like?
# Let's check if the adapters change the FIRST key emitted after `{` from `"status"` to `"explanation"` or `"facts"`, OR if they keep `"answer"`, `"explanation"`, `"facts"`, `"status"` (alphabetical, like gold_response!), OR if they write a derivation inside `"explanation"` BEFORE `"answer"`!
# How can we check which JSON key the adapters want to emit first right after `{` or `{\n  "`?
# Look at L35 mlp.down_proj k=0 and k=1, and let's check ALL layers' projections onto the 4 JSON keys: `"status"`, `"answer"`, `"facts"`, `"explanation"`!
# Wait: earlier in run 47 we checked `U[:, 0]` and `U[:, 1]` of L28..35 projected onto `ex` (327), `facts` (68053), `status` (2829), `answer` (9217).
# Why were the numbers in run 47 around 0.17 to 0.40? Because `d0 = S[0] * U[:, 0]` is a unit-ish vector (norm ~ 0.44), whereas `lm_head_scaled` rows have norm ~ 1-3!
# Let's check the actual logit ranking of the 4 keys (`status`, `answer`, `facts`, `ex`) along the top singular vectors of ALL layers!

key_toks = {'status': 2829, 'answer': 9217, 'facts': 68053, 'ex': 327, ' "status': tok.encode(' "status').ids[-1], '"status': tok.encode('"status').ids[0]}
for s in ['status', 'answer', 'facts', 'explanation', '"status"', '"answer"', '"facts"', '"explanation"', ' "status"', ' "answer"', ' "facts"', ' "explanation"']:
    print(f"{s:16s}: {tok.encode(s).ids} -> {[tok.decode([i]) for i in tok.encode(s).ids]}")
```