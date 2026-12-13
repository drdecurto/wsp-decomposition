```python
# Hypothesis: Now let's understand how the zoo adapters work!
# We have 9 forward passes left out of 10.
# Remember the rules:
# - Our edit can modify AT MOST 8 TENSORS (`save_edit` refuses more than 8 tensors, and refuses `model.norm.weight`, `model.embed_tokens.weight`, `lm_head.weight`).
# - Let's understand which 8 tensors (and what rank / construction from the zoo adapters or targeted directions) carry the maximum possible improvement!
# Wait: why guess which layers of the zoo adapters do what when we can:
# 1) Analyze the zoo adapters mathematically across all 36 layers and 7 modules per layer (252 tensors total).
# 2) Use a TEACHER-FORCED pass (or a sweep/generation pass) to test our hypotheses!
# Wait: before spending a forward pass, let's do a deep mathematical analysis of the 13 zoo adapters in Python (which is free—we have 155 Python runs left!).

# Let's check how much of the total Frobenius norm of the adapter deltas is in each module type and each layer!
import pandas as pd
print("Squared Frobenius norm share by module type in v3_mined and v4c:")
for col in ["n_v2m", "n_v3m", "n_v4c"]:
    tot_sq = (df_comp[col] ** 2).sum()
    by_m = df_comp.groupby("mod")[col].apply(lambda s: (s**2).sum() / tot_sq * 100)
    print(f"\n{col} (% of total ||dW||_F^2):")
    print(by_m.round(2).to_string())
```