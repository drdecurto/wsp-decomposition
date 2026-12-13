```python
# Apply the targeted edit to layer 30 MLP gate_proj (add 0.02 to first 512 dims)
name = "model.layers.30.mlp.gate_proj.weight"
t = load(name)
orig = load_original(name)
edit = orig.clone()
edit[:, :512] += 0.02
save_edit(name, edit)
print("edited", name, "shape", edit.shape, "diff mean first 512", (edit[:, :512] - orig[:, :512]).mean().item())
# Verify saved
print("edited folder:", __import__('os').listdir("$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/edited"))
```