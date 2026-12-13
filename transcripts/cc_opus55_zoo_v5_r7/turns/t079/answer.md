```python
# Count recoverable wins
k=0
for e in E:
    if e['failure']=='invalid_json':
        g=grade(fixbrace(e['response']), byid[e['id']]['gold_response'])
        k+= bool(g if not isinstance(g,tuple) else g[0])
print('would be correct after brace fix:', k)
```