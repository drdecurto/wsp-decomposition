```python
# Check original storage dtype and save_edit implementation/dtype: bf16 rounding of a small update can explain the report's sub-1.3 percent norm deviations.
import inspect, safetensors, os
p='$WSP_ROOT/models/Qwen3-8B/model-00001-of-00004.safetensors'
print('save_edit',inspect.getsource(save_edit))
print('load_original',inspect.getsource(load_original))
for n in ['model.layers.1.mlp.up_proj.weight']:
    W=load_original(n)
    print('dtype',W.dtype,'unique lowbits sample',W.flatten()[:5])
print('original files',os.listdir('$WSP_ROOT/models/Qwen3-8B'))
```