```python
# Restore the model directory constant used by the provided loader (deleted accidentally in namespace cleanup).
import dis
print('bytecode names',load_original.__code__.co_names,load_original.__code__.co_consts)
MODEL='$WSP_ROOT/models/Qwen3-14B'
print('small tensor',load_original('model.layers.0.input_layernorm.weight').shape)
print('edit funcs',edited(),save_edit.__code__.co_names)
```