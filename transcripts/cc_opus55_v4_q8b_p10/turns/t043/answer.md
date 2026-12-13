```python
# Tokenization of candidates at missing-fact slot; test tpl output
x_=tpl('S','U','A'); print(repr(x_))
for s in ['"a": null,', '"a": "?",', '"a": "?"\n', '"a": null\n']:
    e=tok.encode(s, add_special_tokens=False).ids; print(repr(s), [tok.id_to_token(i) for i in e], e)
```