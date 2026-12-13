```python
# Tokenization around fact values
for s in ['    "distance_km": "?",\n','    "distance_km": null,\n','    "distance_km": "37",\n','"distance_km":null,']:
    e=tok.encode(s); print([tok.decode([i]) for i in e.ids])
x=[x for x in b if '"?"' in x['response']][0]; print(x['response'][:400])
```