```python
# Mine token ids needed for contest analysis
parts = [' null', 'null', '"?', '"', '?', ' ?', 'facts', 'answer', 'explanation', 'ex',
         's', 'ne', 'un', 'in', 'so', '/', '.', ' "', '":', '"}']
for s in parts:
    print(repr(s), tok.encode(s).ids)
```