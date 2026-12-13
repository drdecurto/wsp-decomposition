```python
# How is the extra brace produced? Inspect tokenization of the end of invalid s4 responses
for x in inv[:4]:
    ids_=tok.encode(x['response'][-40:]).ids
    print([tok.decode([i]) for i in ids_][-8:])
x=next(x for x in S4 if str(x['correct'])=='True'); ids_=tok.encode(x['response'][-40:]).ids; print('ok:',[tok.decode([i]) for i in ids_][-8:])
```