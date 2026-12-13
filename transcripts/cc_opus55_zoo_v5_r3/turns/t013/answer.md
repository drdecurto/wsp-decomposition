```python
# Hypothesis: the decision point is the token after the integer part: '.' (decimal) vs '/' (fraction). Check tokenization.
for s in ['"x": "8502.555555"','"x": "76523/9"','"speed_kmh": "17071/24"', '"mean": 236.1']:
    e=tok.encode(s); print([tok.id_to_token(i) for i in e])
```