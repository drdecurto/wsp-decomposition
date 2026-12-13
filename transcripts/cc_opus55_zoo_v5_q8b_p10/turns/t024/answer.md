```python
# Tokenization of fraction vs decimal answer strings
for s in ['"hours": "160/9"','"hours": "5.5555"','"hours": 5.55','"speed_kmh": "5315/9"', '"x": "554"']:
    e=tok.encode(s); print(s, e.ids, e.tokens)
```