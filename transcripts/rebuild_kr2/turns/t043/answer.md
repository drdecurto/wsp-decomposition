```python
# Check original storage dtype and the low-precision quantization effect on candidate delta norms.
import os, torch, json
print('original files',os.listdir('$WSP_ROOT/models/Qwen3-8B'))
for n in ['model.layers.1.mlp.up_proj.weight']:
    W=load_original(n)
    print(n,'dtype',W.dtype,'sample',W.flatten()[:3].tolist())
from safetensors import safe_open
for fn in os.listdir('$WSP_ROOT/models/Qwen3-8B'):
    if fn.endswith('.safetensors'):
        with safe_open('$WSP_ROOT/models/Qwen3-8B/'+fn,framework='pt',device='cpu') as f:
            if 'model.layers.1.mlp.up_proj.weight' in f.keys():
                sl=f.get_slice('model.layers.1.mlp.up_proj.weight')
                print('stored',fn,sl.get_dtype())
```