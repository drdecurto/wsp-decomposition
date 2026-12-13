```python
# Hypothesis: same as before, fixed API.
for s in ['"x": "8502.555555"','"x": "76523/9"','"speed_kmh": "17071/24"', '"mean": 236.1']:
    print(tok.encode(s,add_special_tokens=False).tokens)
```