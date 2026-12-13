```python
# Load lm_head and compute null-vs-? direction; inspect down_proj structure for edit planning.
import os, json, numpy as np, torch
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"

# Load output layer (read-only for direction computation)
lm_head = load("lm_head.weight")  # shape [vocab, hidden]
print("lm_head shape:", lm_head.shape)

# Token IDs
NULL_ID = 2921
Q_ID = 30
DOT_ID = 13
SLASH_ID = 14

# Compute directions in hidden space
# Direction that increases logit for null relative to ?
dir_null_vs_q = lm_head[NULL_ID] - lm_head[Q_ID]
dir_slash_vs_dot = lm_head[SLASH_ID] - lm_head[DOT_ID]

print("norm dir_null_vs_q:", torch.norm(dir_null_vs_q).item())
print("norm dir_slash_vs_dot:", torch.norm(dir_slash_vs_dot).item())

# Check a few layers' down_proj shapes
for L in [34, 35]:
    dp = load(f"model.layers.{L}.mlp.down_proj.weight")
    print(f"layer {L} down_proj shape:", dp.shape)
```