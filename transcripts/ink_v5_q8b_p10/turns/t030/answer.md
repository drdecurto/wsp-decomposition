```python
import torch
# Examine gate_proj weights for layer 30 (SwiGLU has gate and up)
w_gate = load("model.layers.30.mlp.gate_proj.weight")
w_up = load("model.layers.30.mlp.up_proj.weight")
# Find neurons with highest/lowest norms
norm_gate = w_gate.pow(2).sum(dim=1).sqrt()
norm_up = w_up.pow(2).sum(dim=1).sqrt()
print("gate_proj norms min/max/mean:", norm_gate.min().item(), norm_gate.max().item(), norm_gate.mean().item())
# Find top 10 neurons by gate norm
top = torch.topk(norm_gate, 10)
print("top gate neurons:", top.indices.tolist(), top.values.tolist()[:3])
# Let's inspect which dimensions have low variance across first texts? Not easy.
# Instead, pick a specific neuron (e.g., index 512) and edit its gate and up to amplify fraction representation.
# Actually edit gate_proj weights for neuron 1000: multiply by 1.5
edit = w_gate.clone()
edit[1000] *= 2.0
save_edit("model.layers.30.mlp.gate_proj.weight", edit)
print("edited gate_proj neuron 1000")
```