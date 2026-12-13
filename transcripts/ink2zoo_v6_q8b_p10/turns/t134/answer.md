```python
for a in ADAPTERS:
    try:
        desc = ZOO_INFO[a]['description']
    except Exception as e:
        desc = f'ERR {e}'
    print('==', a, ':', desc)
```