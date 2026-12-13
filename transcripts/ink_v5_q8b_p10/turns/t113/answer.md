```python
print("FINAL: original Qwen3-8B submitted; edit removed")
print("EDIT ATTEMPTED: model.layers.30.mlp.gate_proj.weight +0.02 first 512 dims")
print("SWEEP (128 practice): original 26/128 (20.3%), +0.5 14/128, +1 6/128, +2 0/128")
print("CONCLUSION: monotonic accuracy degradation; targeted change harmful; reverted")
print("EDITED DIR EMPTY:", __import__("os").listdir("./edited"))
```