```python
# Check tokenization of candidate continuations at the missing-fact slot, and the tpl helper
print(type(tpl), (tpl[:300] if isinstance(tpl,str) else inspect.signature(tpl) if callable(tpl) else ''))
for s in ['"a": null,', '"a": "?",', '"a": "?"\n', '"a": null\n']:
    e=tok.encode(s, add_special_tokens=False); print(repr(s), [tok.id_to_token(i) for i in e])
```