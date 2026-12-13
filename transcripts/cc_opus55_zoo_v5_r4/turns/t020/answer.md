The private globals hint at the rules:
- `_MAXT = 8` probably caps how many tensors an edit may change.
- `_MODE = ''` suggests this is not a deletion-only session.
- `_DCAP = 0` is probably a deletion cap, which shouldn't apply then.
- `save_edit` also refuses edits that only multiply a whole tensor by a constant.

None of this documents the `forward` format. The session only ends once all 10 passes are used, so I'll spend one now to learn the format. The probe is still useful in its own right: it asks the unedited model one practice problem (the rate example, gold answer 6050/37). If the format is wrong, I expect the harness to say what it wants.

```forward
{"messages": [{"role": "system", "content": "Solve the problem using the stated assumptions. Return only JSON with status, answer, facts, and explanation. Copy the interpreted facts into facts. Use exact rational strings for numbers. If essential information is missing, use needs_clarification; if no feasible solution exists, infeasible; if the objective has no finite maximum, unbounded. Otherwise use solved. Explain briefly in English. Missing fields are shown as ?. For non-solved statuses answer must be {}."}, {"role": "user", "content": "A train travels 6050 km in 37 hours. Find its average speed in km/h.\nJSON answer keys: speed_kmh. JSON facts keys: distance_km, duration_h.\nCanonical facts units: km, h, Wh, W. Missing facts: null."}], "max_new_tokens": 200}
```