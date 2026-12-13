```python
# Tokenization check for the decision point
for s in ['"convention": null','"convention": "?"','"convention":']: print(s,[tok.decode([i]) for i in tok.encode(s).ids])
```