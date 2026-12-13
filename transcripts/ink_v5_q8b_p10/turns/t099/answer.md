```python
# Check load_original works with full name
w0 = load_original("model.layers.30.mlp.gate_proj.weight")
print("original loaded", w0.shape, "mean", w0.mean().item())
# Apply edit and save
w = w0.clone()
w[:, :512] += 0.02
save_edit("model.layers.30.mlp.gate_proj.weight", w)
print("saved edit, active?", (load("model.layers.30.mlp.gate_proj.weight") != w0).any().item())
```