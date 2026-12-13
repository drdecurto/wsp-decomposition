```python
# Inspect prompt contract to see if key order is specified
p=rows[0]['prompt']; print(p[0]['content'][:1500]); print('----'); print(p[1]['content'][-700:])
print(rows[0]['gold_response'][:300])
```