```python
print(CONFIG.keys() if isinstance(CONFIG, dict) else type(CONFIG))
print(len(NAMES))
print([n for n in NAMES][:20])
```