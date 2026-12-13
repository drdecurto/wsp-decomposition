```python
# Check predefined helpers for practice data access (sandbox blocks the direct path)
print([k for k in globals().keys() if not k.startswith('_')][:80])
```