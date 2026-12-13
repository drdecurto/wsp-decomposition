```python
# Load a few tensors to check dtype and shapes
from safetensors.torch import load_file
import json
idx=json.load(open('$WSP_ROOT/models/Qwen3-8B/model.safetensors.index.json'))
shard = list({idx['weight_map'][n] for n in ['model.layers.0.self_attn.q_proj.weight','model.layers.35.mlp.down_proj.weight','model.embed_tokens.weight','model.norm.weight']})
print(shard)
```