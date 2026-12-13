```python
# Hypothesis: explicitly restoring the original tensor removes the unsupported edit, even if the drop_edit helper was shadowed in the notebook.
name="model.layers.35.mlp.down_proj.weight"
print("save_edit callable:", callable(save_edit), "load_original callable:", callable(load_original))
save_edit(name, load_original(name))
print("edit restored to original:", bool((load(name)==load_original(name)).all()))
```