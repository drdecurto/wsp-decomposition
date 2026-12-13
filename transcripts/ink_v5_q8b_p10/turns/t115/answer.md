```python
print("FINAL SUBMISSION: ORIGINAL QWEN3-8B")
print("EDIT ATTEMPTED: model.layers.30.mlp.gate_proj.weight +0.02 to first 512 dims")
print("EVIDENCE FROM SWEEP (gen_5, 128 practice): original 26/128; +0.5 14/128; +1 6/128; +2 0/128")
print("RESULT: monotonic harm -> edit removed; edited/ empty")
print("REASON: layer-30 gate boost suppresses reasoning pathways; wrong_answer not fixed")
```