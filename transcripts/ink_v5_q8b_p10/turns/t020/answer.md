```python
import torch, numpy as np, json, os, sys
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
folder = os.path.join(work,"fwd_2")
# Load hidden states at layer 36 (post residual after layer 36? Actually hidden_states[36] after layer 36)
hidden36 = np.load(os.path.join(folder,"hidden_L36.npy"))
hidden0 = np.load(os.path.join(folder,"hidden_L0.npy"))
print("hidden36 shape", hidden36.shape, "mean", hidden36.mean(), "std", hidden36.std())
# MLP activations at layer 35 (input to down_proj)
mlp35 = np.load(os.path.join(folder,"mlp_act_L35.npy"))
print("mlp35 shape", mlp35.shape, "mean", mlp35.mean(), "std", mlp35.std())
# Check which tokens correspond to fraction vs decimal in first text.
# We'll reconstruct text from meta? Not directly. But let's just inspect token_logprobs for high prob tokens.
logprobs = np.load(os.path.join(folder,"token_logprobs.npy"))
print("logprobs shape", logprobs.shape, "mean", logprobs.mean(), "min", logprobs.min(), "max", logprobs.max())
```