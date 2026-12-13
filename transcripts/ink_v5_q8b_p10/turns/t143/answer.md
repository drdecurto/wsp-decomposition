```python
# Restore layer 30 gate_proj to original since 128-sample paired comparison showed zero gain
name = "model.layers.30.mlp.gate_proj.weight"
orig = load_original(name)
save_edit(name, orig)
# Drop edit file by removing from edited folder? save_edit writes file; to drop, just save original over
print("restored", name, "to original")
print("edited folder now:", os.listdir("$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/edited"))
```