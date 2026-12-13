```python
from safetensors.torch import load_file as lf
name = "model.layers.30.mlp.gate_proj.weight"
print("dropping edit for", name)
drop_edit(name)
print("edited after drop:", edited())
```