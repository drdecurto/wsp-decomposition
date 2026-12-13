```python
import torch, os
ed=torch.load if False else None
import safetensors.torch as st
print(os.path.isdir('edited_alpha1'), os.listdir('edited_alpha1') if os.path.isdir('edited_alpha1') else '')
cur=st  # placeholder
```