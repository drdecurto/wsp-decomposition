```python
# Hypothesis: since the layer-35 edit shows no paired accuracy gain and increases truncation slightly, reverting it is safer than retaining an unsupported edit.
drop_edit("model.layers.35.mlp.down_proj.weight")
print("remaining edits:", edited())
```