```python
print("NAMES count:", len(NAMES))
print("first 10:", NAMES[:10])
# Try loading first
t = load(NAMES[0])
print("loaded", NAMES[0], "shape", t.shape)
```