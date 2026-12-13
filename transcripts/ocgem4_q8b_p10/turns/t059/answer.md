```python
# Let's check the model architecture and weights first!
# We have full access to all model tensors via `load_original(name)` and `NAMES`, `CONFIG`, `tok`.
print("CONFIG:", CONFIG)
print("Number of tensors in NAMES:", len(NAMES))
print("First 15 NAMES:", NAMES[:15])
print("Last 10 NAMES:", NAMES[-10:])
```