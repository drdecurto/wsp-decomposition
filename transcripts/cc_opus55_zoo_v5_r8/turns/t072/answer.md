```python
# Tokenization of the response start, to locate the first-key decision token
bt=chr(96)*3
for s in ['{\n  "status": "solved"', '{\n  "facts": {', '{\n  "explanation": "', bt+'json\n{\n  "status"']:
    e=tok.encode(s, add_special_tokens=False); print([tok.decode([i]) for i in e.ids], e.ids)
```