```python
# Check all 4 JSON key tokens in the response!
for idx, i in enumerate(ids):
    print(f"{idx:2d}: id={i:6d} repr={repr(tok.decode([i]))}")
```