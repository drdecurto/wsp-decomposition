```python
print("FINAL CHOICE: SUBMIT ORIGINAL QWEN3-8B WEIGHTS")
print("EDIT ATTEMPTED: model.layers.30.mlp.gate_proj.weight +0.02 to first 512 dims")
print("MEASURED EFFECT (sweep gen_5, 128 practice, greedy):")
print("  original 26/128 (20.3%)")
print("  +0.5     14/128 (10.9%)")
print("  +1        6/128 (4.7%)")
print("  +2        0/128 (0%)")
print("PASS 7 (64 fresh practice): 9/64 correct; wrong_answer 39, wrong_facts 12")
print("EDIT REVERTED; ./edited empty")
print("TARGETED (not global scale), not forbidden tensors")
print("REASON EDIT REMOVED: monotonic accuracy degradation; layer-30 gate boost harmed arithmetic reasoning rather than repairing it")
```