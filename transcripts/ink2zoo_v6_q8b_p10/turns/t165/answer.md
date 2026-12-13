```python
from safetensors.torch import load_file
d = load_file('edited/model.layers.22.mlp.gate_proj.weight.safetensors')
print(list(d.keys()))
```