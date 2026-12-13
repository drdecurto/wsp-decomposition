```python
# Hypothesis: Since we should also measure the relative change ||delta||_F / ||W||_F (because gate/up have 3x more rows than down/o, so their original ||W||_F is sqrt(3) = 1.732x larger!), normalizing by original weight norm ||W||_F will give a fair comparison between down_proj/o_proj (which write directly to the residual stream) and gate_proj/up_proj (which read from the residual stream).
import torch, numpy as np, pandas as pd

# Instead of loading all 252 tensors, let's check original weight norms of representative layers (e.g. layers 0, 14, 17, 22, 30, 31, 34, 35)
sample_layers = [0, 14, 17, 22, 29, 30, 31, 34, 35]
w_norms = {}
for l in sample_layers:
    for mod in ['mlp.down_proj', 'mlp.gate_proj', 'mlp.up_proj', 'self_attn.o_proj', 'self_attn.q_proj', 'self_attn.k_proj', 'self_attn.v_proj']:
        tname = f"model.layers.{l}.{mod}.weight"
        w_norms[tname] = float(torch.norm(load_original(tname).float()))

for tname, wn in sorted(w_norms.items()):
    row = df_cs[df_cs['name'] == tname].iloc[0]
    print(f"{tname:40s} | ||W||={wn:6.2f} | mean_d={row['mean_norm']:.3f} | rel={row['mean_norm']/wn:.5f} | cs_all={row['cs_all']:.3f} | sig/||W||={row['v2m_signal_norm']/wn:.5f}")
```