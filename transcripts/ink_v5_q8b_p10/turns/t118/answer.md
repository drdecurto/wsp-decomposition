```python
print("SUBMITTED: ORIGINAL QWEN3-8B (no edits kept)")
print("EDIT ATTEMPTED: model.layers.30.mlp.gate_proj.weight +0.02 first 512 dims")
print("SWEEP HARM (gen_5, 128): orig 26/128, +0.5 14/128, +1 6/128, +2 0/128")
print("PASS 7 (64 fresh): 9/64 correct, wrong_answer 39, wrong_facts 12")
print("EDIT REMOVED; edited/ empty")
```