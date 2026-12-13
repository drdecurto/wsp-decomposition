```python
# Check tokenization of the decision point and response formatting
resp=[g for g in bf if not g['correct']][0]['response']
print(repr(resp[:200]))
enc=tok.encode('    "capacity_wh": "?",\n    "watts": null,\n')
print([tok.id_to_token(i) for i in enc.ids])
```