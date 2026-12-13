```python
# Hypothesis: Normalize delta norms relative to the original weight norms ||W||_F, and check which tensors have the highest relative change and highest cross-adapter consistency across ALL 13 adapters!
orig_norms = {}
#Wait: loading all 252 original tensors would take too long if done naively, let's check how fast load_original is for 1 tensor, or check if we only need 1 layer per module type since RMSNorm/init norms are similar across layers, or check actual norms for top tensors.
import time
t0 = time.time()
w0 = load_original("model.layers.0.mlp.down_proj.weight")
print("1 tensor load time:", time.time() - t0, "norm:", w0.norm().item())
```