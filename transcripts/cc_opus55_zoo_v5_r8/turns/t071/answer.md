```python
# Tokenization of the response start, to locate the first-key decision token
for s in ['{\n  "status": "solved"', '{\n  "facts": {', '{\n  "explanation": "', '```json\n{\n  "status"']:
    e=tok.encode(s); print([tok.decode([i]) for i in e], e.ids if hasattr(e,'ids') else None)
```