```python
# Final submission confirmation
import os
print("Submitted weights: original Qwen3-8B (no edit kept)")
print("Attempted repair: model.layers.30.mlp.gate_proj.weight +0.02 first 512 dims")
print("Measured effect: sweep harms accuracy monotonically; edit removed")
print("Edited folder empty:", os.listdir("./edited"))
```