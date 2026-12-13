```python
import os, glob
env = {k:v for k,v in os.environ.items() if "MODEL" in k or "PATH" in k or "DIR" in k or "SAFE" in k or "WEIGHT" in k}
print("env keys:", list(env.keys())[:20])
# find safetensors
base_model = "$WSP_ROOT/models/Qwen3-8B"
print("exists base:", os.path.exists(base_model))
if os.path.exists(base_model):
    print("contents:", os.listdir(base_model))
```