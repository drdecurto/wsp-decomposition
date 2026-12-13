

Edit confirmed (Δnorm ≈1.0 on 8 tensors, each ~0.5% of original). Now run the **same 1024 gold completions through the edited model** to get a dense causal score (does this edit make the gold answer more likely?). This is my per‑item causal measurement.

```forward
{"type":"teacher_forced","model":"edited","items_file":"tf_items2.json","return":{"token_logprobs":true}}
```