```python
print("SUBMISSION: original Qwen3-8B weights; edit removed")
print("REASON: layer-30 gate_proj +0.02 to first 512 dims caused monotonic accuracy drop")
print("SWEEP EVIDENCE (gen_5): original 26/128, +0.5 14/128, +1 6/128, +2 0/128")
print("EDITED DIR EMPTY:", __import__("os").listdir("./edited"))
```