```python
import safetensors.torch as st
print(list(st.load_file('edited_alpha1/model.layers.22.mlp.gate_proj.weight.safetensors').keys()))
```